"""SQLite storage for anonymous citizen feedback in VAARADHI.

Privacy & Accuracy Rules:
- Stores only service/checklist feedback, rating (1-5), language, and optional suggestions.
- Never collects PII (no name, phone, email, Aadhaar, or IP address).
- Never alters verified civic document checklists automatically.
"""

from __future__ import annotations

import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "vaaradhi_feedback.db"


def get_db_path() -> Path:
    custom = os.getenv("FEEDBACK_DB_PATH", "").strip()
    return Path(custom) if custom else DEFAULT_DB_PATH


def init_feedback_db(db_path: Optional[Path] = None) -> Path:
    target = db_path or get_db_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(target)) as conn:
        with conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS citizen_feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    institution_id TEXT NOT NULL,
                    service_id TEXT,
                    language TEXT NOT NULL,
                    was_helpful TEXT NOT NULL,
                    checklist_accurate TEXT NOT NULL,
                    rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
                    suggestions TEXT NOT NULL DEFAULT ''
                )
                """
            )
    return target


def save_feedback(
    *,
    institution_id: str,
    service_id: Optional[str],
    language: str,
    was_helpful: str,
    checklist_accurate: str,
    rating: int,
    suggestions: str = "",
    db_path: Optional[Path] = None,
) -> int:
    target = init_feedback_db(db_path)
    created_at = datetime.now(timezone.utc).isoformat()
    cleaned_suggestions = (suggestions or "").strip()[:500]
    cleaned_service_id = (service_id or "").strip()[:80] or None

    with closing(sqlite3.connect(target)) as conn:
        with conn:
            cursor = conn.execute(
                """
                INSERT INTO citizen_feedback (
                    created_at,
                    institution_id,
                    service_id,
                    language,
                    was_helpful,
                    checklist_accurate,
                    rating,
                    suggestions
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    created_at,
                    institution_id,
                    cleaned_service_id,
                    language,
                    was_helpful,
                    checklist_accurate,
                    rating,
                    cleaned_suggestions,
                ),
            )
            return int(cursor.lastrowid)
