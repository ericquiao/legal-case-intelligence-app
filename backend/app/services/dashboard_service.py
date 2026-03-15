from __future__ import annotations

from typing import Optional

from sqlalchemy.orm import Session

from app.models.matter import Matter


def get_matter_dashboard(db: Session, matter_id: int) -> Optional[dict]:
    matter = db.query(Matter).filter(Matter.id == matter_id).first()
    if matter is None:
        return None

    recent_documents = [
        {
            "document_id": link.document.id,
            "filename": link.document.original_filename,
            "document_type": link.document.extraction.document_type if link.document.extraction else None,
            "uploaded_at": link.document.created_at.isoformat(),
        }
        for link in sorted(matter.documents, key=lambda item: item.created_at, reverse=True)[:5]
    ]

    hearings = [
        {
            "id": hearing.id,
            "hearing_date": hearing.hearing_date.isoformat(),
            "hearing_time": hearing.hearing_time.isoformat() if hearing.hearing_time else None,
            "purpose": hearing.purpose,
            "confirmation_status": hearing.confirmation_status,
            "status": hearing.status,
        }
        for hearing in sorted(matter.hearings, key=lambda item: item.hearing_date)
    ]

    return {
        "matter": {
            "id": matter.id,
            "case_title": matter.case_title,
            "docket_number": matter.docket_number,
            "case_type": matter.case_type,
            "court_agency": matter.court_agency,
            "branch": matter.branch,
            "client_name": matter.client_name,
            "opposing_party": matter.opposing_party,
            "status": matter.status,
            "current_stage": matter.current_stage,
            "notes": matter.notes,
            "updated_at": matter.updated_at.isoformat(),
        },
        "recent_documents": recent_documents,
        "hearings": hearings,
        "activity_summary": {
            "total_documents": len(matter.documents),
            "total_hearings": len(matter.hearings),
            "last_updated": matter.updated_at.isoformat(),
        },
    }
