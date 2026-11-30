"""Civic service guidance engine for VAARADHI.

Supports:
1. Reliable Demo Mode (default, zero API key required) backed by verified AP MeeSeva data.
2. Optional Gemini API explanation polishing when GEMINI_API_KEY is configured and DEMO_MODE=false,
   strictly grounded in the verified checklist and automatically falling back to Demo Mode on failure.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from data.ap_meeseva_services import (
    AP_MEESEVA_SERVICES,
    INSTITUTION_LABELS,
    LAST_VERIFIED_DATE,
    OTHER_INSTITUTION_GUIDANCE,
)

SUPPORTED_LANGUAGES = ("en", "te", "hi")


def _load_local_env() -> None:
    """Load backend/.env if present without requiring third-party dotenv."""
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
    if not os.path.exists(env_path):
        return
    try:
        with open(env_path, "r", encoding="utf-8") as handle:
            for raw_line in handle:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                if key and key not in os.environ:
                    os.environ[key] = value
    except OSError:
        pass


_load_local_env()


def normalize_language(language: str | None) -> str:
    if language in SUPPORTED_LANGUAGES:
        return language
    return "en"


def match_ap_meeseva_service(
    query: str, service_id: str | None = None
) -> dict[str, Any] | None:
    """Match a service by explicit service_id or multilingual keyword matching."""
    if service_id and service_id in AP_MEESEVA_SERVICES:
        return AP_MEESEVA_SERVICES[service_id]

    lowered = (query or "").strip().lower()
    if not lowered:
        return None

    best_match = None
    best_score = 0
    for service in AP_MEESEVA_SERVICES.values():
        score = sum(1 for kw in service["keywords"] if kw.lower() in lowered)
        if score > best_score:
            best_score = score
            best_match = service
    return best_match


def build_whatsapp_checklist(
    *,
    language: str,
    institution_name: str,
    branch: str,
    service_name: str,
    documents: list[dict[str, str]],
    official_source_url: str,
    last_verified: str,
    fees_note: str,
) -> tuple[str, str]:
    """Generate a clean citizen-reviewable WhatsApp checklist message and Click-to-Chat URL."""
    headers = {
        "en": {
            "title": "VAARADHI Civic Checklist",
            "inst": "Institution",
            "loc": "Branch / Location",
            "svc": "Service",
            "docs": "Documents to Carry",
            "note": "Note",
            "src": "Official Source",
            "ver": "Last Verified",
        },
        "te": {
            "title": "VAARADHI పౌర సేవా చెక్‌లిస్ట్",
            "inst": "సంస్థ",
            "loc": "శాఖ / ప్రాంతం",
            "svc": "సేవ",
            "docs": "తీసుకెళ్ళాల్సిన పత్రాలు",
            "note": "గమనిక",
            "src": "అధికారిక వెబ్‌సైట్",
            "ver": "చివరిగా నిర్ధారించిన తేదీ",
        },
        "hi": {
            "title": "VAARADHI नागरिक दस्तावेज़ सूची",
            "inst": "संस्थान",
            "loc": "शाखा / स्थान",
            "svc": "सेवा",
            "docs": "साथ ले जाने वाले दस्तावेज़",
            "note": "नोट",
            "src": "अधिकृत पोर्टल",
            "ver": "अंतिम सत्यापन तिथि",
        },
    }[language]

    doc_lines = []
    for idx, doc in enumerate(documents, start=1):
        tag = f" [{doc['status_label']}]" if doc.get("status_label") else ""
        doc_lines.append(f"{idx}. {doc['name']}{tag}")

    lines = [
        f"*{headers['title']}*",
        f"{headers['inst']}: {institution_name}",
        f"{headers['loc']}: {branch}",
        f"{headers['svc']}: {service_name}",
        "",
        f"*{headers['docs']}:*",
        *doc_lines,
        "",
        f"{headers['note']}: {fees_note}",
        f"{headers['src']}: {official_source_url}",
        f"{headers['ver']}: {last_verified}",
    ]
    message = "\n".join(lines)
    whatsapp_url = f"https://wa.me/?text={urllib.parse.quote(message, safe='')}"
    return message, whatsapp_url


STATUS_LABELS = {
    "mandatory": {"en": "Mandatory", "te": "తప్పనిసరి", "hi": "अनिवार्य"},
    "recommended": {"en": "Helpful / Recommended", "te": "సహాయకరం", "hi": "सहायक / अनुशंसित"},
    "conditional": {"en": "If Applicable", "te": "వర్తిస్తే", "hi": "यदि लागू हो"},
    "optional": {"en": "Optional", "te": "ఐచ్ఛికం", "hi": "वैकल्पिक"},
    "requires_confirmation": {
        "en": "Confirm at Counter",
        "te": "కౌంటర్‌లో నిర్ధారించండి",
        "hi": "काउंटर पर पुष्टि करें",
    },
}


def _localize_doc(doc: dict[str, Any], language: str) -> dict[str, str]:
    status = doc.get("status", "mandatory")
    return {
        "name": doc["name"][language],
        "note": doc["note"][language],
        "status": status,
        "status_label": STATUS_LABELS.get(status, STATUS_LABELS["mandatory"])[language],
    }


def _optional_gemini_summary(
    *,
    query: str,
    language: str,
    service_name: str,
    base_explanation: str,
    documents: list[dict[str, str]],
) -> tuple[str | None, str]:
    """Optionally polish explanation using Gemini REST API without inventing facts.

    Returns (optional_text, active_mode). Never raises; falls back to Demo Mode.
    """
    demo_mode_flag = os.getenv("DEMO_MODE", "true").strip().lower() != "false"
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if demo_mode_flag or not api_key:
        return None, "demo"

    lang_name = {"en": "English", "te": "Telugu", "hi": "Hindi"}[language]
    doc_titles = "; ".join(d["name"] for d in documents)
    prompt = (
        f"You are VAARADHI, a civic guidance assistant in India. Answer strictly in {lang_name}.\n"
        f"Citizen question: {query}\n"
        f"Matched service: {service_name}\n"
        f"Verified explanation: {base_explanation}\n"
        f"Verified document list: {doc_titles}\n"
        "Rewrite a warm, simple 2-3 sentence summary in plain language. "
        "CRITICAL RULE: Do NOT invent fees, processing timelines, or extra documents not listed above."
    )

    model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash").strip()
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{urllib.parse.quote(model)}:generateContent?key={urllib.parse.quote(api_key)}"
    )
    payload = json.dumps(
        {"contents": [{"parts": [{"text": prompt}]}]}
    ).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        text = (
            body.get("candidates", [{}])[0]
            .get("content", {})
            .get("parts", [{}])[0]
            .get("text", "")
            .strip()
        )
        if text:
            return text, "gemini"
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError, IndexError):
        pass
    return None, "demo"


def generate_guidance(
    *,
    query: str,
    institution: str,
    branch: str,
    language: str,
    service_id: str | None = None,
    follow_up_answers: dict[str, str] | None = None,
) -> dict[str, Any]:
    lang = normalize_language(language)
    inst_key = institution if institution in INSTITUTION_LABELS else "meeseva"
    inst_name = INSTITUTION_LABELS[inst_key][lang]
    clean_branch = (branch or "").strip() or {
        "en": "Local Service Counter",
        "te": "స్థానిక సేవా కౌంటర్",
        "hi": "स्थानीय सेवा काउंटर",
    }[lang]
    answers = follow_up_answers or {}

    matched_service = match_ap_meeseva_service(query, service_id=service_id)

    # If user picked MeeSeva OR asked clearly about an AP MeeSeva certificate
    if matched_service and (inst_key == "meeseva" or service_id in AP_MEESEVA_SERVICES):
        documents = [_localize_doc(d, lang) for d in matched_service["base_documents"]]

        questions_out = []
        unanswered_count = 0
        for q in matched_service["follow_up_questions"]:
            qid = q["id"]
            selected_val = answers.get(qid)
            valid_values = {opt["value"] for opt in q["options"]}
            if selected_val not in valid_values:
                selected_val = None
                unanswered_count += 1
            else:
                cond_key = f"{qid}:{selected_val}"
                for cond_doc in matched_service["conditional_documents"].get(cond_key, []):
                    documents.append(_localize_doc(cond_doc, lang))

            questions_out.append(
                {
                    "id": qid,
                    "question": q["question"][lang],
                    "selected_value": selected_val,
                    "options": [
                        {"value": opt["value"], "label": opt["label"][lang]}
                        for opt in q["options"]
                    ],
                }
            )

        # If user hasn't answered follow-ups yet, include a helpful preview note for conditional docs
        if unanswered_count > 0:
            preview_note = {
                "en": "Answer the quick follow-up questions below to tailor this checklist to your exact situation.",
                "te": "మీ పరిస్థితికి అనుగుణంగా ఖచ్చితమైన పత్రాల జాబితా కోసం కింది ప్రశ్నలకు సమాధానం ఇవ్వండి.",
                "hi": "अपनी स्थिति के अनुसार सटीक दस्तावेज़ सूची पाने के लिए नीचे दिए गए प्रश्नों का उत्तर दें।",
            }[lang]
        else:
            preview_note = None

        base_explanation = matched_service["simple_explanation"][lang]
        ai_text, mode = _optional_gemini_summary(
            query=query,
            language=lang,
            service_name=matched_service["name"][lang],
            base_explanation=base_explanation,
            documents=documents,
        )
        explanation = ai_text or base_explanation
        speech_summary = f"{matched_service['name'][lang]}. {explanation}"

        whatsapp_message, whatsapp_url = build_whatsapp_checklist(
            language=lang,
            institution_name=inst_name,
            branch=clean_branch,
            service_name=matched_service["name"][lang],
            documents=documents,
            official_source_url=matched_service["official_source_url"],
            last_verified=matched_service["last_verified"],
            fees_note=matched_service["fees_and_timeline_note"][lang],
        )

        return {
            "mode": mode,
            "matched_service_id": matched_service["id"],
            "service_name": matched_service["name"][lang],
            "department": matched_service["department"][lang],
            "institution_id": inst_key,
            "institution_name": inst_name,
            "branch": clean_branch,
            "language": lang,
            "simple_explanation": explanation,
            "speech_summary": speech_summary,
            "follow_up_hint": preview_note,
            "information_needed": matched_service["information_needed"][lang],
            "follow_up_questions": questions_out,
            "needs_follow_up": unanswered_count > 0,
            "document_checklist": documents,
            "official_steps": matched_service["official_steps"][lang],
            "fees_and_timeline_note": matched_service["fees_and_timeline_note"][lang],
            "requires_confirmation": matched_service["requires_confirmation"][lang],
            "official_source_url": matched_service["official_source_url"],
            "secondary_source_url": matched_service.get("secondary_source_url"),
            "last_verified": matched_service["last_verified"],
            "whatsapp_message": whatsapp_message,
            "whatsapp_url": whatsapp_url,
        }

    # MeeSeva query that didn't match one of the 4 verified AP MeeSeva services yet
    if inst_key == "meeseva":
        fallback_name = {
            "en": "AP MeeSeva General Guidance",
            "te": "AP MeeSeva సాధారణ మార్గదర్శకం",
            "hi": "AP MeeSeva सामान्य मार्गदर्शन",
        }[lang]
        fallback_exp = {
            "en": (
                "Verified AP MeeSeva checklists are ready for Birth Certificate, Income Certificate, "
                "Caste (Integrated) Certificate, and Residence Certificate. Select one of those services "
                "or mention it in your question for a tailored checklist."
            ),
            "te": (
                "ప్రస్తుతం జనన, ఆదాయ, కుల (ఇంటిగ్రేటెడ్), మరియు నివాస ధృవీకరణ పత్రాల కోసం పూర్తి నిర్ధారిత "
                "AP MeeSeva మార్గదర్శకాలు అందుబాటులో ఉన్నాయి. దయచేసి వాటిలో ఒకదాన్ని ఎంచుకోండి."
            ),
            "hi": (
                "अभी जन्म, आय, जाति (एकीकृत), और निवास प्रमाण पत्रों के लिए सत्यापित AP MeeSeva सूचियाँ उपलब्ध हैं। "
                "सटीक सूची के लिए इनमें से कोई सेवा चुनें या उसका नाम लिखें।"
            ),
        }[lang]
        docs = [
            _localize_doc(
                {
                    "name": {
                        "en": "Aadhaar Card / Valid Government Photo ID",
                        "te": "ఆధార్ కార్డు / ప్రభుత్వ ఫోటో గుర్తింపు కార్డు",
                        "hi": "आधार कार्ड / मान्य सरकारी फोटो पहचान पत्र",
                    },
                    "note": {
                        "en": "Confirm specific certificate annexures at your MeeSeva / Sachivalayam counter",
                        "te": "మీసేవ / సచివాలయ కౌంటర్‌లో అదనపు పత్రాలను నిర్ధారించుకోండి",
                        "hi": "मीसेवा / सचिवालय काउंटर पर आवश्यक अतिरिक्त दस्तावेज़ों की पुष्टि करें",
                    },
                    "status": "requires_confirmation",
                },
                lang,
            )
        ]
        fees_note = {
            "en": "Exact documents, fees, and timelines for other MeeSeva services require confirmation at ap.meeseva.gov.in or your local MeeSeva counter.",
            "te": "ఇతర MeeSeva సేవల పత్రాలు, రుసుములు మరియు సమయాన్ని ap.meeseva.gov.in లేదా స్థానిక కౌంటర్‌లో నిర్ధారించుకోండి.",
            "hi": "अन्य MeeSeva सेवाओं के दस्तावेज़, शुल्क और समय की पुष्टि ap.meeseva.gov.in या स्थानीय काउंटर पर करें।",
        }[lang]
        whatsapp_message, whatsapp_url = build_whatsapp_checklist(
            language=lang,
            institution_name=inst_name,
            branch=clean_branch,
            service_name=fallback_name,
            documents=docs,
            official_source_url="https://ap.meeseva.gov.in/",
            last_verified=LAST_VERIFIED_DATE,
            fees_note=fees_note,
        )
        return {
            "mode": "demo",
            "matched_service_id": None,
            "service_name": fallback_name,
            "department": {
                "en": "Andhra Pradesh MeeSeva / Grama-Ward Sachivalayam",
                "te": "ఆంధ్రప్రదేశ్ మీసేవ / గ్రామ-వార్డు సచివాలయం",
                "hi": "आंध्र प्रदेश मीसेवा / ग्राम-वार्ड सचिवालय",
            }[lang],
            "institution_id": inst_key,
            "institution_name": inst_name,
            "branch": clean_branch,
            "language": lang,
            "simple_explanation": fallback_exp,
            "speech_summary": f"{fallback_name}. {fallback_exp}",
            "follow_up_hint": None,
            "information_needed": [],
            "follow_up_questions": [],
            "needs_follow_up": False,
            "document_checklist": docs,
            "official_steps": [],
            "fees_and_timeline_note": fees_note,
            "requires_confirmation": [
                {
                    "en": "Service-specific documents and fee schedule at ap.meeseva.gov.in",
                    "te": "ap.meeseva.gov.in లో సంబంధిత సేవా పత్రాలు మరియు ఫీజు వివరాలు",
                    "hi": "ap.meeseva.gov.in पर सेवा-विशिष्ट दस्तावेज़ और शुल्क विवरण",
                }[lang]
            ],
            "official_source_url": "https://ap.meeseva.gov.in/",
            "secondary_source_url": None,
            "last_verified": LAST_VERIFIED_DATE,
            "whatsapp_message": whatsapp_message,
            "whatsapp_url": whatsapp_url,
        }

    # Non-MeeSeva institution (Banks / Post Office / Other Civic Services) — honest general guide
    inst_guide = OTHER_INSTITUTION_GUIDANCE[inst_key]
    docs = [_localize_doc(d, lang) for d in inst_guide["documents"]]
    fees_note = {
        "en": "Branch-specific forms, charges, and processing timelines require confirmation at the counter.",
        "te": "సంబంధిత శాఖ ఫారాలు, రుసుములు మరియు సమయాన్ని కౌంటర్‌లో నిర్ధారించుకోండి.",
        "hi": "शाखा-विशिष्ट फॉर्म, शुल्क और समय-सीमा की पुष्टि काउंटर पर करें।",
    }[lang]
    whatsapp_message, whatsapp_url = build_whatsapp_checklist(
        language=lang,
        institution_name=inst_name,
        branch=clean_branch,
        service_name=inst_guide["name"][lang],
        documents=docs,
        official_source_url=inst_guide["official_source_url"],
        last_verified=LAST_VERIFIED_DATE,
        fees_note=fees_note,
    )
    return {
        "mode": "demo",
        "matched_service_id": service_id,
        "service_name": inst_guide["name"][lang],
        "department": inst_name,
        "institution_id": inst_key,
        "institution_name": inst_name,
        "branch": clean_branch,
        "language": lang,
        "simple_explanation": inst_guide["simple_explanation"][lang],
        "speech_summary": f"{inst_guide['name'][lang]}. {inst_guide['simple_explanation'][lang]}",
        "follow_up_hint": None,
        "information_needed": [],
        "follow_up_questions": [],
        "needs_follow_up": False,
        "document_checklist": docs,
        "official_steps": [],
        "fees_and_timeline_note": fees_note,
        "requires_confirmation": [fees_note],
        "official_source_url": inst_guide["official_source_url"],
        "secondary_source_url": None,
        "last_verified": LAST_VERIFIED_DATE,
        "whatsapp_message": whatsapp_message,
        "whatsapp_url": whatsapp_url,
    }
