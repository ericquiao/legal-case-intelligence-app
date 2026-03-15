from __future__ import annotations

import re
from datetime import date, datetime, time
from typing import Optional


def _parse_date(raw_value: Optional[str]) -> Optional[date]:
    if not raw_value:
        return None
    try:
        return datetime.strptime(raw_value, "%B %d, %Y").date()
    except ValueError:
        return None


def _parse_time(raw_value: Optional[str]) -> Optional[time]:
    if not raw_value:
        return None
    for fmt in ("%I:%M %p", "%I %p"):
        try:
            return datetime.strptime(raw_value, fmt).time()
        except ValueError:
            continue
    return None


def extract_fields(ocr_text: str) -> dict:
    case_title_match = re.search(
        r"([A-Z][A-Za-z.\s]+v\.\s?[A-Z][A-Za-z.\s]+)",
        ocr_text,
        re.IGNORECASE,
    )
    docket_match = re.search(r"(?:Case No\.|Criminal Case No\.|NLRC Case No\.)\s*([A-Z]+-\d{2}-\d+)", ocr_text)
    hearing_date_match = re.search(r"on ([A-Z][a-z]+ \d{1,2}, \d{4})", ocr_text)
    hearing_time_match = re.search(r"at (\d{1,2}:\d{2}\s?[AP]M)", ocr_text)
    purpose_match = re.search(r"(PRE-TRIAL|Mandatory conference|Conference|Arraignment)", ocr_text, re.IGNORECASE)

    case_title = case_title_match.group(1).strip() if case_title_match else None
    docket_number = docket_match.group(1).strip() if docket_match else None
    hearing_date = _parse_date(hearing_date_match.group(1) if hearing_date_match else None)
    hearing_time = _parse_time(hearing_time_match.group(1) if hearing_time_match else None)
    hearing_purpose = purpose_match.group(1).strip() if purpose_match else None

    if "NOTICE OF HEARING" in ocr_text.upper():
        document_type = "Notice of Hearing"
    elif "NOTICE OF CONFERENCE" in ocr_text.upper():
        document_type = "Notice"
    elif "POSITION PAPER" in ocr_text.upper():
        document_type = "Position Paper"
    else:
        document_type = "Legal Document"

    party_names = []
    if case_title and " v. " in case_title:
        left, right = case_title.split(" v. ", 1)
        party_names = [left.strip(), right.strip()]

    return {
        "document_type": document_type,
        "case_title": case_title,
        "docket_number": docket_number,
        "party_names": party_names,
        "hearing_date": hearing_date,
        "hearing_time": hearing_time,
        "hearing_purpose": hearing_purpose,
        "extracted_text": ocr_text,
        "extraction_version": "mock-v1",
        "is_mocked": True,
    }
