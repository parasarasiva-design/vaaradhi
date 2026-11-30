import os
import urllib.parse
from contextlib import asynccontextmanager
from typing import Dict, List, Literal, Optional

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from data.ap_meeseva_services import (
    AP_MEESEVA_SERVICES,
    INSTITUTION_LABELS,
    LAST_VERIFIED_DATE,
)
from services.feedback_store import init_feedback_db, save_feedback
from services.guidance_engine import generate_guidance, normalize_language


def parse_allowed_origins() -> List[str]:
    """Build normalized CORS origin list from ALLOWED_ORIGINS and optional FRONTEND_URL."""
    raw_origins = os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173",
    )
    origins = [
        origin.strip().rstrip("/")
        for origin in raw_origins.split(",")
        if origin.strip()
    ]
    frontend_url = os.getenv("FRONTEND_URL", "").strip().rstrip("/")
    if frontend_url and frontend_url not in origins:
        origins.append(frontend_url)
    return origins


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_feedback_db()
    yield


app = FastAPI(
    title="Vaaradhi API",
    description="Voice-first Civic Service Guidance Assistant",
    version="1.2.0",
    lifespan=lifespan,
)

allowed_origins = parse_allowed_origins()
allowed_origin_regex = os.getenv("ALLOWED_ORIGIN_REGEX", "").strip() or None

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_origin_regex=allowed_origin_regex,
    allow_credentials="*" not in allowed_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


class GuidanceRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=600)
    institution: str = Field(default="meeseva")
    branch: str = Field(default="")
    language: str = Field(default="en")
    service_id: Optional[str] = Field(default=None)
    follow_up_answers: Dict[str, str] = Field(default_factory=dict)


class WhatsAppPreviewRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2500)


class FeedbackRequest(BaseModel):
    institution_id: str = Field(default="meeseva")
    service_id: Optional[str] = Field(default=None, max_length=80)
    language: Literal["en", "te", "hi"] = Field(default="en")
    was_helpful: Literal["yes", "partially", "no"]
    checklist_accurate: Literal["yes", "partially", "no", "unsure"]
    rating: int = Field(..., ge=1, le=5)
    suggestions: str = Field(default="", max_length=500)


FEEDBACK_ACK = {
    "en": "Thank you! Your feedback has been recorded to help improve Vaaradhi.",
    "te": "ధన్యవాదాలు! Vaaradhi సేవలను మెరుగుపరచడానికి మీ అభిప్రాయం నమోదు చేయబడింది.",
    "hi": "धन्यवाद! Vaaradhi को बेहतर बनाने के लिए आपकी प्रतिक्रिया सहेजी गई है।",
}


@app.get("/")
def home():
    return {
        "message": "Welcome to Vaaradhi",
        "status": "Backend is running successfully",
        "demo_mode": os.getenv("DEMO_MODE", "true").lower() != "false",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "demo_mode": os.getenv("DEMO_MODE", "true").lower() != "false",
        "verified_ap_meeseva_services": len(AP_MEESEVA_SERVICES),
        "last_verified": LAST_VERIFIED_DATE,
    }


@app.get("/api/services")
def list_services(institution: str = "meeseva", language: str = "en"):
    lang = normalize_language(language)
    if institution not in INSTITUTION_LABELS:
        raise HTTPException(status_code=400, detail="Unsupported institution category.")

    services = [
        {
            "id": svc["id"],
            "name": svc["name"][lang],
            "department": svc["department"][lang],
            "official_source_url": svc["official_source_url"],
            "last_verified": svc["last_verified"],
        }
        for svc in AP_MEESEVA_SERVICES.values()
        if svc["institution"] == institution
    ]
    return {
        "institution": institution,
        "institution_name": INSTITUTION_LABELS[institution][lang],
        "language": lang,
        "services": services,
    }


@app.post("/api/guidance")
def get_civic_guidance(payload: GuidanceRequest):
    cleaned_query = payload.query.strip()
    if not cleaned_query:
        raise HTTPException(
            status_code=422,
            detail="Please enter or speak a question before requesting guidance.",
        )

    return generate_guidance(
        query=cleaned_query,
        institution=payload.institution,
        branch=payload.branch,
        language=payload.language,
        service_id=payload.service_id,
        follow_up_answers=payload.follow_up_answers,
    )


@app.post("/api/whatsapp-preview")
def build_whatsapp_preview(payload: WhatsAppPreviewRequest):
    cleaned_message = payload.message.strip()
    if not cleaned_message:
        raise HTTPException(status_code=422, detail="Checklist message cannot be empty.")

    whatsapp_url = f"https://wa.me/?text={urllib.parse.quote(cleaned_message, safe='')}"
    return {
        "message": cleaned_message,
        "whatsapp_url": whatsapp_url,
    }


@app.post("/api/feedback")
def submit_citizen_feedback(payload: FeedbackRequest):
    if payload.institution_id not in INSTITUTION_LABELS:
        raise HTTPException(status_code=422, detail="Invalid institution category.")

    feedback_id = save_feedback(
        institution_id=payload.institution_id,
        service_id=payload.service_id,
        language=payload.language,
        was_helpful=payload.was_helpful,
        checklist_accurate=payload.checklist_accurate,
        rating=payload.rating,
        suggestions=payload.suggestions,
    )
    return {
        "status": "recorded",
        "feedback_id": feedback_id,
        "message": FEEDBACK_ACK[payload.language],
    }


if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("main:app", host=host, port=port)
