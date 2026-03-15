from __future__ import annotations


HEARING_KEYWORDS = ("notice of hearing", "hearing", "set for", "conference", "arraignment", "pre-trial")


def detect_hearing(extraction: dict) -> dict:
    extracted_text = (extraction.get("extracted_text") or "").lower()
    has_keyword = any(keyword in extracted_text for keyword in HEARING_KEYWORDS)
    hearing_date = extraction.get("hearing_date")
    hearing_time = extraction.get("hearing_time")
    purpose = extraction.get("hearing_purpose")

    if has_keyword and hearing_date:
        return {
            "detected": True,
            "hearing_date": hearing_date,
            "hearing_time": hearing_time,
            "purpose": purpose or "Hearing",
            "location": None,
            "confidence_score": 0.93,
            "reason": "keyword_and_date_detected",
        }

    return {
        "detected": False,
        "hearing_date": None,
        "hearing_time": None,
        "purpose": None,
        "location": None,
        "confidence_score": 0.0,
        "reason": "no_hearing_detected",
    }
