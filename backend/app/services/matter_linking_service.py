from __future__ import annotations

from typing import Optional

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.matter import Matter


def _normalize(value: Optional[str]) -> str:
    return " ".join((value or "").lower().split())


def suggest_matter(db: Session, extraction: dict) -> dict:
    docket_number = extraction.get("docket_number")
    case_title = extraction.get("case_title")
    party_names = extraction.get("party_names", [])

    if docket_number:
        exact = db.query(Matter).filter(Matter.docket_number == docket_number).first()
        if exact:
            return {
                "top_match": exact,
                "confidence_score": 0.99,
                "reason_code": "docket_match",
                "alternatives": [],
            }

    alternatives = []
    normalized_title = _normalize(case_title)
    if normalized_title:
        title_matches = (
            db.query(Matter)
            .filter(Matter.case_title.ilike(f"%{case_title.split(' v. ')[0].strip()}%"))
            .limit(3)
            .all()
        )
        for matter in title_matches:
            if _normalize(matter.case_title) == normalized_title:
                return {
                    "top_match": matter,
                    "confidence_score": 0.92,
                    "reason_code": "title_match",
                    "alternatives": [],
                }
            alternatives.append(
                {
                    "matter": matter,
                    "confidence_score": 0.68,
                    "reason_code": "partial_title_match",
                }
            )

    if party_names:
        overlap = (
            db.query(Matter)
            .filter(
                or_(
                    Matter.case_title.ilike(f"%{party_names[0]}%"),
                    Matter.opposing_party.ilike(f"%{party_names[-1]}%"),
                )
            )
            .limit(3)
            .all()
        )
        if overlap:
            return {
                "top_match": overlap[0],
                "confidence_score": 0.62,
                "reason_code": "party_overlap",
                "alternatives": [
                    {"matter": item, "confidence_score": 0.55, "reason_code": "party_overlap"}
                    for item in overlap[1:]
                ],
            }

    return {
        "top_match": None,
        "confidence_score": 0.0,
        "reason_code": "no_match",
        "alternatives": alternatives,
    }
