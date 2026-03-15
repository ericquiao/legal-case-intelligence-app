from __future__ import annotations

from datetime import date, datetime, time
from typing import Optional
from typing import Any

from pydantic import BaseModel


class MatterCreateRequest(BaseModel):
    case_title: str
    docket_number: Optional[str] = None
    case_type: Optional[str] = None
    court_agency: Optional[str] = None
    branch: Optional[str] = None
    client_name: Optional[str] = None
    opposing_party: Optional[str] = None
    status: str = "Active"
    current_stage: str = "Filed"
    notes: Optional[str] = None


class MatterListItem(BaseModel):
    id: int
    case_title: str
    docket_number: Optional[str] = None
    case_type: Optional[str] = None
    status: str
    current_stage: str
    court_agency: Optional[str] = None
    branch: Optional[str] = None
    updated_at: datetime


class MatterDashboardResponse(BaseModel):
    matter: dict[str, Any]
    recent_documents: list[dict[str, Any]]
    hearings: list[dict[str, Any]]
    activity_summary: dict[str, Any]


class MatterSearchResponse(BaseModel):
    items: list[MatterListItem]


class HearingSummary(BaseModel):
    id: int
    hearing_date: date
    hearing_time: Optional[time] = None
    purpose: Optional[str] = None
    confirmation_status: str
