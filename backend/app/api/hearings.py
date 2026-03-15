from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.hearing import Hearing
from app.schemas.hearing import HearingConfirmRequest

router = APIRouter(prefix="/api/hearings", tags=["hearings"])


@router.post("/confirm")
def confirm_hearing(payload: HearingConfirmRequest, db: Session = Depends(get_db)) -> dict:
    hearing = Hearing(**payload.dict())
    db.add(hearing)
    db.commit()
    db.refresh(hearing)
    return {
        "id": hearing.id,
        "matter_id": hearing.matter_id,
        "document_id": hearing.document_id,
        "hearing_date": hearing.hearing_date.isoformat(),
        "hearing_time": hearing.hearing_time.isoformat() if hearing.hearing_time else None,
        "purpose": hearing.purpose,
        "location": hearing.location,
        "status": hearing.status,
        "confirmation_status": hearing.confirmation_status,
    }


@router.get("/{hearing_id}")
def get_hearing(hearing_id: int, db: Session = Depends(get_db)) -> dict:
    hearing = db.query(Hearing).filter(Hearing.id == hearing_id).first()
    if hearing is None:
        raise HTTPException(status_code=404, detail="Hearing not found.")
    return {
        "id": hearing.id,
        "matter_id": hearing.matter_id,
        "document_id": hearing.document_id,
        "hearing_date": hearing.hearing_date.isoformat(),
        "hearing_time": hearing.hearing_time.isoformat() if hearing.hearing_time else None,
        "purpose": hearing.purpose,
        "location": hearing.location,
        "status": hearing.status,
        "confirmation_status": hearing.confirmation_status,
    }
