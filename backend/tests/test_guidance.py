import os
import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from fastapi import HTTPException
from pydantic import ValidationError

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from main import (  # noqa: E402
    FeedbackRequest,
    GuidanceRequest,
    WhatsAppPreviewRequest,
    build_whatsapp_preview,
    get_civic_guidance,
    health,
    home,
    list_services,
    parse_allowed_origins,
    submit_citizen_feedback,
)


class VaaradhiBackendTests(unittest.TestCase):
    def test_root_and_health(self):
        root_res = home()
        self.assertEqual(root_res["status"], "Backend is running successfully")
        self.assertTrue(root_res["demo_mode"])

        health_res = health()
        self.assertEqual(health_res["status"], "healthy")
        self.assertEqual(health_res["verified_ap_meeseva_services"], 4)

    def test_list_services_multilingual(self):
        for lang in ("en", "te", "hi"):
            res = list_services(institution="meeseva", language=lang)
            self.assertEqual(res["language"], lang)
            self.assertEqual(len(res["services"]), 4)

    def test_all_four_ap_meeseva_services(self):
        queries = {
            "birth-cert": "What documents for birth certificate?",
            "income-cert": "aadaaya certificate requirements",
            "caste-cert": "How to get caste certificate?",
            "residence-cert": "Need residence certificate for passport",
        }
        for expected_id, query in queries.items():
            for lang in ("en", "te", "hi"):
                res = get_civic_guidance(
                    GuidanceRequest(
                        query=query,
                        institution="meeseva",
                        branch="Vijayawada Central MeeSeva Desk",
                        language=lang,
                    )
                )
                self.assertEqual(res["matched_service_id"], expected_id)
                self.assertEqual(res["language"], lang)
                self.assertEqual(res["mode"], "demo")
                self.assertTrue(res["official_source_url"].startswith("https://"))
                self.assertTrue(res["whatsapp_url"].startswith("https://wa.me/?text="))

    def test_follow_up_refinement_changes_checklist(self):
        initial = get_civic_guidance(
            GuidanceRequest(
                query="birth certificate",
                institution="meeseva",
                branch="Vijayawada Central MeeSeva Desk",
                language="en",
                service_id="birth-cert",
            )
        )
        self.assertTrue(initial["needs_follow_up"])

        refined = get_civic_guidance(
            GuidanceRequest(
                query="birth certificate",
                institution="meeseva",
                branch="Vijayawada Central MeeSeva Desk",
                language="en",
                service_id="birth-cert",
                follow_up_answers={"birth_case": "late", "area_type": "rural"},
            )
        )
        self.assertFalse(refined["needs_follow_up"])
        doc_names = " ".join(d["name"] for d in refined["document_checklist"])
        self.assertIn("Non-Availability Certificate", doc_names)
        self.assertIn("Gram Panchayat", doc_names)

    def test_non_meeseva_guidance_and_empty_query_validation(self):
        bank_res = get_civic_guidance(
            GuidanceRequest(
                query="Re-KYC documents",
                institution="banks",
                branch="City Main Bank Branch",
                language="en",
            )
        )
        self.assertEqual(bank_res["institution_id"], "banks")
        self.assertGreaterEqual(len(bank_res["requires_confirmation"]), 1)

        with self.assertRaises(HTTPException) as ctx:
            get_civic_guidance(
                GuidanceRequest(
                    query="   ",
                    institution="meeseva",
                    language="en",
                )
            )
        self.assertEqual(ctx.exception.status_code, 422)

    def test_whatsapp_preview(self):
        res = build_whatsapp_preview(
            WhatsAppPreviewRequest(message="VAARADHI Test Checklist")
        )
        self.assertEqual(res["whatsapp_url"], "https://wa.me/?text=VAARADHI%20Test%20Checklist")

    def test_citizen_feedback_sqlite_storage_and_validation(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            db_file = Path(tmp_dir) / "test_feedback.db"
            prev_env = os.environ.get("FEEDBACK_DB_PATH")
            os.environ["FEEDBACK_DB_PATH"] = str(db_file)
            try:
                before_guidance = get_civic_guidance(
                    GuidanceRequest(
                        query="Income certificate",
                        institution="meeseva",
                        branch="Vijayawada Central MeeSeva Desk",
                        language="en",
                        service_id="income-cert",
                    )
                )

                for lang in ("en", "te", "hi"):
                    res = submit_citizen_feedback(
                        FeedbackRequest(
                            institution_id="meeseva",
                            service_id="income-cert",
                            language=lang,
                            was_helpful="yes",
                            checklist_accurate="yes",
                            rating=5,
                            suggestions="Clear checklist.",
                        )
                    )
                    self.assertEqual(res["status"], "recorded")
                    self.assertGreater(res["feedback_id"], 0)
                    self.assertTrue(res["message"])

                with closing(sqlite3.connect(db_file)) as conn:
                    rows = conn.execute(
                        "SELECT institution_id, service_id, language, was_helpful, checklist_accurate, rating, suggestions FROM citizen_feedback ORDER BY id"
                    ).fetchall()
                self.assertEqual(len(rows), 3)
                self.assertEqual(
                    rows[0],
                    ("meeseva", "income-cert", "en", "yes", "yes", 5, "Clear checklist."),
                )

                # Verify negative feedback never mutates verified AP MeeSeva requirements
                submit_citizen_feedback(
                    FeedbackRequest(
                        institution_id="meeseva",
                        service_id="income-cert",
                        language="en",
                        was_helpful="no",
                        checklist_accurate="no",
                        rating=1,
                        suggestions="Test negative feedback",
                    )
                )
                after_guidance = get_civic_guidance(
                    GuidanceRequest(
                        query="Income certificate",
                        institution="meeseva",
                        branch="Vijayawada Central MeeSeva Desk",
                        language="en",
                        service_id="income-cert",
                    )
                )
                self.assertEqual(
                    before_guidance["document_checklist"],
                    after_guidance["document_checklist"],
                )

                with self.assertRaises(ValidationError):
                    FeedbackRequest(
                        institution_id="meeseva",
                        language="en",
                        was_helpful="yes",
                        checklist_accurate="yes",
                        rating=6,
                    )

                with self.assertRaises(HTTPException) as ctx:
                    submit_citizen_feedback(
                        FeedbackRequest(
                            institution_id="unknown-inst",
                            language="en",
                            was_helpful="yes",
                            checklist_accurate="yes",
                            rating=4,
                        )
                    )
                self.assertEqual(ctx.exception.status_code, 422)
            finally:
                if prev_env is None:
                    os.environ.pop("FEEDBACK_DB_PATH", None)
                else:
                    os.environ["FEEDBACK_DB_PATH"] = prev_env

    def test_cors_origin_parsing_and_demo_mode_without_api_key(self):
        prev_allowed = os.environ.get("ALLOWED_ORIGINS")
        prev_frontend = os.environ.get("FRONTEND_URL")
        prev_demo = os.environ.get("DEMO_MODE")
        prev_key = os.environ.get("GEMINI_API_KEY")

        try:
            os.environ["ALLOWED_ORIGINS"] = "https://vaaradhi.vercel.app/, http://localhost:5173/"
            os.environ["FRONTEND_URL"] = "https://custom-vaaradhi.vercel.app/"
            origins = parse_allowed_origins()
            self.assertEqual(
                origins,
                [
                    "https://vaaradhi.vercel.app",
                    "http://localhost:5173",
                    "https://custom-vaaradhi.vercel.app",
                ],
            )

            # Even if DEMO_MODE=false, missing GEMINI_API_KEY must fall back cleanly to Demo Mode
            os.environ["DEMO_MODE"] = "false"
            os.environ["GEMINI_API_KEY"] = ""
            res = get_civic_guidance(
                GuidanceRequest(
                    query="Income certificate",
                    institution="meeseva",
                    branch="Vijayawada Central MeeSeva Desk",
                    language="en",
                    service_id="income-cert",
                )
            )
            self.assertEqual(res["mode"], "demo")
            self.assertEqual(res["matched_service_id"], "income-cert")
        finally:
            for key, prev in (
                ("ALLOWED_ORIGINS", prev_allowed),
                ("FRONTEND_URL", prev_frontend),
                ("DEMO_MODE", prev_demo),
                ("GEMINI_API_KEY", prev_key),
            ):
                if prev is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = prev


if __name__ == "__main__":
    unittest.main()
