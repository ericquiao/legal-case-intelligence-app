from __future__ import annotations

from datetime import date, time
from typing import Optional

from pydantic import BaseModel


class HearingConfirmRequest(BaseModel):
    matter_id: int
    document_id: Optional[int] = None
    hearing_date: date
    hearing_time: Optional[time] = None
    purpose: Optional[str] = None
    location: Optional[str] = None
    status: str = "Scheduled"
    confirmation_status: str = "Confirmed"


class HearingResponse(BaseModel):
    id: int
    matter_id: int
    document_id: Optional[int] = None
    hearing_date: date
    hearing_time: Optional[time] = None
    purpose: Optional[str] = None
    location: Optional[str] = None
    status: str
    confirmation_status: str
