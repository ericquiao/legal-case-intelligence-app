from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.upload import ConfirmMatterRequest, ConfirmMatterResponse, UploadReviewResponse
from app.services.upload_service import confirm_matter, get_review_payload, process_upload

router = APIRouter(prefix="/api/uploads", tags=["uploads"])


@router.post("", response_model=UploadReviewResponse)
def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db)) -> dict:
    return process_upload(db, file)


@router.get("/{document_id}/review", response_model=UploadReviewResponse)
def get_upload_review(document_id: int, db: Session = Depends(get_db)) -> dict:
    payload = get_review_payload(db, document_id)
    if payload is None:
        raise HTTPException(status_code=404, detail="Uploaded document not found.")
    return payload


@router.post("/{document_id}/confirm-matter", response_model=ConfirmMatterResponse)
def confirm_document_matter(
    document_id: int,
    payload: ConfirmMatterRequest,
    db: Session = Depends(get_db),
) -> dict:
    response = confirm_matter(db, document_id, payload)
    if response is None:
        raise HTTPException(status_code=404, detail="Unable to confirm matter for this document.")
    return response
