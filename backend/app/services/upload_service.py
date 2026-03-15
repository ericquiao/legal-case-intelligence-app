from __future__ import annotations

import json
import shutil
import uuid
from pathlib import Path
from typing import Optional

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_extraction import DocumentExtraction
from app.models.matter import Matter
from app.models.matter_document_link import MatterDocumentLink
from app.schemas.upload import ConfirmMatterRequest
from app.services.hearing_detection_service import detect_hearing
from app.services.matter_linking_service import suggest_matter
from app.services.mock_extraction_service import extract_fields
from app.services.mock_ocr_service import generate_mock_ocr_text

STORAGE_DIR = Path(__file__).resolve().parents[1] / "storage" / "uploads"


def _serialize_document(document: Document) -> dict:
    return {
        "id": document.id,
        "original_filename": document.original_filename,
        "mime_type": document.mime_type,
        "file_size": document.file_size,
        "upload_status": document.upload_status,
        "created_at": document.created_at.isoformat(),
    }


def _serialize_candidate(matter: Optional[Matter], confidence_score: float, reason_code: str) -> dict:
    return {
        "matter_id": matter.id if matter else None,
        "case_title": matter.case_title if matter else None,
        "docket_number": matter.docket_number if matter else None,
        "confidence_score": confidence_score,
        "reason_code": reason_code,
    }


def _build_review_payload(document: Document, db: Session) -> dict:
    extraction_record = document.extraction
    extraction = {
        "document_type": extraction_record.document_type,
        "case_title": extraction_record.extracted_case_title,
        "docket_number": extraction_record.extracted_docket_number,
        "party_names": json.loads(extraction_record.extracted_party_names_json or "[]"),
        "hearing_date": extraction_record.extracted_hearing_date,
        "hearing_time": extraction_record.extracted_hearing_time,
        "hearing_purpose": extraction_record.extracted_hearing_purpose,
        "extracted_text": extraction_record.ocr_text,
        "extraction_version": extraction_record.extraction_version,
        "is_mocked": extraction_record.is_mocked,
    }
    suggestion = suggest_matter(db, extraction)
    hearing_draft = detect_hearing(extraction)
    alternatives = [
        _serialize_candidate(item["matter"], item["confidence_score"], item["reason_code"])
        for item in suggestion["alternatives"]
    ]
    return {
        "document": _serialize_document(document),
        "extraction": extraction,
        "matter_suggestion": _serialize_candidate(
            suggestion["top_match"],
            suggestion["confidence_score"],
            suggestion["reason_code"],
        ),
        "alternative_matches": alternatives,
        "hearing_draft": hearing_draft,
    }


def process_upload(db: Session, upload_file: UploadFile) -> dict:
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
    stored_filename = f"{uuid.uuid4().hex}_{upload_file.filename}"
    destination = STORAGE_DIR / stored_filename
    with destination.open("wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)

    file_size = destination.stat().st_size
    document = Document(
        original_filename=upload_file.filename,
        stored_filename=stored_filename,
        mime_type=upload_file.content_type,
        file_size=file_size,
        storage_path=str(destination),
        uploaded_by_user_id=1,
        upload_status="processed",
    )
    db.add(document)
    db.flush()

    ocr_text = generate_mock_ocr_text(upload_file.filename)
    extraction = extract_fields(ocr_text)
    extraction_record = DocumentExtraction(
        document_id=document.id,
        ocr_text=extraction["extracted_text"],
        document_type=extraction["document_type"],
        extracted_case_title=extraction["case_title"],
        extracted_docket_number=extraction["docket_number"],
        extracted_party_names_json=json.dumps(extraction["party_names"]),
        extracted_hearing_date=extraction["hearing_date"],
        extracted_hearing_time=extraction["hearing_time"],
        extracted_hearing_purpose=extraction["hearing_purpose"],
        extraction_version=extraction["extraction_version"],
        is_mocked=extraction["is_mocked"],
    )
    db.add(extraction_record)
    db.commit()
    db.refresh(document)
    return _build_review_payload(document, db)


def get_review_payload(db: Session, document_id: int) -> Optional[dict]:
    document = db.query(Document).filter(Document.id == document_id).first()
    if document is None or document.extraction is None:
        return None
    return _build_review_payload(document, db)


def confirm_matter(db: Session, document_id: int, payload: ConfirmMatterRequest) -> Optional[dict]:
    document = db.query(Document).filter(Document.id == document_id).first()
    if document is None or document.extraction is None:
        return None

    matter: Optional[Matter] = None
    if payload.matter_id:
        matter = db.query(Matter).filter(Matter.id == payload.matter_id).first()
    elif payload.create_new:
        matter = Matter(
            case_title=payload.case_title or document.extraction.extracted_case_title or "Untitled Matter",
            docket_number=payload.docket_number or document.extraction.extracted_docket_number,
            case_type=payload.case_type or "Unspecified",
            court_agency=payload.court_agency,
            branch=payload.branch,
            client_name=payload.client_name,
            opposing_party=payload.opposing_party,
            status="Active",
            current_stage="Filed",
            notes=payload.notes,
        )
        db.add(matter)
        db.flush()

    if matter is None:
        return None

    existing_link = (
        db.query(MatterDocumentLink)
        .filter(MatterDocumentLink.matter_id == matter.id, MatterDocumentLink.document_id == document.id)
        .first()
    )
    if existing_link is None:
        db.add(
            MatterDocumentLink(
                matter_id=matter.id,
                document_id=document.id,
                link_source="user_confirmed",
                confidence_score=1.0,
                is_primary=True,
            )
        )

    db.commit()
    hearing_detected = bool(document.extraction.extracted_hearing_date)
    return {
        "matter_id": matter.id,
        "next_step": "confirm_hearing" if hearing_detected else "view_matter_dashboard",
        "hearing_detected": hearing_detected,
    }
