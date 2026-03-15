from __future__ import annotations

from datetime import date, time
from typing import Any, Optional

from pydantic import BaseModel


class MatterCandidate(BaseModel):
    matter_id: Optional[int]
    case_title: Optional[str]
    docket_number: Optional[str]
    confidence_score: float
    reason_code: str


class HearingDraft(BaseModel):
    detected: bool
    hearing_date: Optional[date] = None
    hearing_time: Optional[time] = None
    purpose: Optional[str] = None
    location: Optional[str] = None
    confidence_score: float = 0.0
    reason: Optional[str] = None


class ExtractionData(BaseModel):
    document_type: Optional[str] = None
    case_title: Optional[str] = None
    docket_number: Optional[str] = None
    party_names: list[str] = []
    hearing_date: Optional[date] = None
    hearing_time: Optional[time] = None
    hearing_purpose: Optional[str] = None
    extracted_text: str
    extraction_version: str = "mock-v1"
    is_mocked: bool = True


class UploadReviewResponse(BaseModel):
    document: dict[str, Any]
    extraction: ExtractionData
    matter_suggestion: MatterCandidate
    alternative_matches: list[MatterCandidate]
    hearing_draft: HearingDraft


class ConfirmMatterRequest(BaseModel):
    matter_id: Optional[int] = None
    create_new: bool = False
    case_title: Optional[str] = None
    docket_number: Optional[str] = None
    case_type: Optional[str] = None
    court_agency: Optional[str] = None
    branch: Optional[str] = None
    client_name: Optional[str] = None
    opposing_party: Optional[str] = None
    notes: Optional[str] = None


class ConfirmMatterResponse(BaseModel):
    matter_id: int
    next_step: str
    hearing_detected: bool
