from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.matter import Matter
from app.schemas.matter import MatterCreateRequest
from app.services.dashboard_service import get_matter_dashboard

router = APIRouter(prefix="/api/matters", tags=["matters"])


@router.get("")
def list_matters(q: Optional[str] = Query(default=None), db: Session = Depends(get_db)) -> dict:
    query = db.query(Matter)
    if q:
        query = query.filter(
            (Matter.case_title.ilike(f"%{q}%"))
            | (Matter.docket_number.ilike(f"%{q}%"))
            | (Matter.client_name.ilike(f"%{q}%"))
            | (Matter.opposing_party.ilike(f"%{q}%"))
        )
    items = query.order_by(Matter.updated_at.desc()).all()
    return {
        "items": [
            {
                "id": item.id,
                "case_title": item.case_title,
                "docket_number": item.docket_number,
                "case_type": item.case_type,
                "status": item.status,
                "current_stage": item.current_stage,
                "court_agency": item.court_agency,
                "branch": item.branch,
                "updated_at": item.updated_at.isoformat(),
            }
            for item in items
        ]
    }


@router.post("")
def create_matter(payload: MatterCreateRequest, db: Session = Depends(get_db)) -> dict:
    matter = Matter(**payload.dict())
    db.add(matter)
    db.commit()
    db.refresh(matter)
    return {"id": matter.id}


@router.get("/{matter_id}")
def get_matter(matter_id: int, db: Session = Depends(get_db)) -> dict:
    payload = get_matter_dashboard(db, matter_id)
    if payload is None:
        raise HTTPException(status_code=404, detail="Matter not found.")
    return payload
