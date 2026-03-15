from __future__ import annotations

from pathlib import Path


FIXTURE_TEXT_BY_KEY = {
    "hearing_notice": """
        REPUBLIC OF THE PHILIPPINES
        REGIONAL TRIAL COURT MANILA BRANCH 34
        People of the Philippines v. Juan Dela Cruz
        Criminal Case No. CR-24-019
        NOTICE OF HEARING
        The case is set for PRE-TRIAL on April 18, 2026 at 9:00 AM
        at RTC Manila Branch 34.
    """,
    "new_matter_notice": """
        HUMAN SETTLEMENTS ADJUDICATORY COMMISSION
        Maria Santos v. Prime Crest Estates Inc.
        Case No. HSAC-26-778
        NOTICE OF CONFERENCE
        Mandatory conference is scheduled on May 06, 2026 at 1:30 PM
        at HSAC NCR Adjudication Division B.
    """,
    "labor_filing": """
        NATIONAL LABOR RELATIONS COMMISSION
        Pedro Cruz v. North Harbor Logistics
        NLRC Case No. NLRC-24-118
        POSITION PAPER
        Separation pay and illegal dismissal claims are discussed herein.
    """,
    "default": """
        LEGAL DOCUMENT
        This is a mocked OCR result for a generic uploaded legal document.
    """,
}


def resolve_fixture_key(filename: str) -> str:
    normalized = Path(filename).stem.lower().replace("-", "_")
    if "hearing" in normalized or "notice" in normalized:
        if "new" in normalized or "hsac" in normalized:
            return "new_matter_notice"
        return "hearing_notice"
    if "labor" in normalized or "position" in normalized:
        return "labor_filing"
    return "default"


def generate_mock_ocr_text(filename: str) -> str:
    fixture_key = resolve_fixture_key(filename)
    return " ".join(FIXTURE_TEXT_BY_KEY.get(fixture_key, FIXTURE_TEXT_BY_KEY["default"]).split())
