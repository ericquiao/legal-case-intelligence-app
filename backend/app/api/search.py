from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.document import Document
from app.models.matter import Matter

router = APIRouter(prefix="/api/search", tags=["search"])


@router.get("")
def search_records(q: str = Query(default=""), db: Session = Depends(get_db)) -> dict:
    matters = (
        db.query(Matter)
        .filter(
            (Matter.case_title.ilike(f"%{q}%"))
            | (Matter.docket_number.ilike(f"%{q}%"))
            | (Matter.opposing_party.ilike(f"%{q}%"))
        )
        .limit(10)
        .all()
    )
    documents = (
        db.query(Document)
        .filter(Document.original_filename.ilike(f"%{q}%"))
        .limit(10)
        .all()
    )
    return {
        "matters": [
            {"id": matter.id, "case_title": matter.case_title, "docket_number": matter.docket_number}
            for matter in matters
        ],
        "documents": [
            {"id": document.id, "filename": document.original_filename}
            for document in documents
        ],
    }
