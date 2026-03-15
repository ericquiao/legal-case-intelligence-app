from __future__ import annotations

import json
from datetime import date, datetime, time, timedelta

from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_extraction import DocumentExtraction
from app.models.hearing import Hearing
from app.models.matter import Matter
from app.models.matter_document_link import MatterDocumentLink
from app.models.stage_history import StageHistory
from app.models.user import User


TODAY = date.today()
NOW = datetime.utcnow()

MATTER_SEED = [
    {
        "case_title": "People of the Philippines v. Juan Dela Cruz",
        "docket_number": "CR-24-019",
        "case_type": "Criminal",
        "court_agency": "RTC Manila",
        "branch": "Branch 34",
        "client_name": "People of the Philippines",
        "opposing_party": "Juan Dela Cruz",
        "status": "Active",
        "current_stage": "Pre-Trial",
        "notes": "Primary criminal case used for hearing notice uploads.",
        "created_at": NOW - timedelta(days=210),
    },
    {
        "case_title": "People of the Philippines v. Ramon Villanueva",
        "docket_number": "CR-25-118",
        "case_type": "Criminal",
        "court_agency": "RTC Quezon City",
        "branch": "Branch 89",
        "client_name": "People of the Philippines",
        "opposing_party": "Ramon Villanueva",
        "status": "Active",
        "current_stage": "Arraignment",
        "notes": "Criminal matter with active arraignment scheduling.",
        "created_at": NOW - timedelta(days=185),
    },
    {
        "case_title": "Ana Reyes v. Silver Heights Development Corp.",
        "docket_number": "CV-25-441",
        "case_type": "Civil",
        "court_agency": "RTC Makati",
        "branch": "Branch 137",
        "client_name": "Ana Reyes",
        "opposing_party": "Silver Heights Development Corp.",
        "status": "Active",
        "current_stage": "Trial",
        "notes": "Damages and breach-of-contract complaint.",
        "created_at": NOW - timedelta(days=160),
    },
    {
        "case_title": "Estate of Roberto Mendoza",
        "docket_number": "SP-25-052",
        "case_type": "Special Proceedings",
        "court_agency": "RTC Pasig",
        "branch": "Branch 68",
        "client_name": "Lucia Mendoza",
        "opposing_party": "Unknown Heirs",
        "status": "Active",
        "current_stage": "Compliance",
        "notes": "Petition for settlement of estate and issuance of letters.",
        "created_at": NOW - timedelta(days=145),
    },
    {
        "case_title": "Pedro Cruz v. North Harbor Logistics",
        "docket_number": "NLRC-24-118",
        "case_type": "Labor",
        "court_agency": "NLRC NCR",
        "branch": "NCR Case Room",
        "client_name": "Pedro Cruz",
        "opposing_party": "North Harbor Logistics",
        "status": "Active",
        "current_stage": "Mandatory Conference",
        "notes": "Labor matter used for no-hearing mock uploads.",
        "created_at": NOW - timedelta(days=132),
    },
    {
        "case_title": "Luzviminda Torres v. Golden Palm Manufacturing",
        "docket_number": "NLRC-25-204",
        "case_type": "Labor",
        "court_agency": "NLRC Region IV-A",
        "branch": "Lipa City",
        "client_name": "Luzviminda Torres",
        "opposing_party": "Golden Palm Manufacturing",
        "status": "For Decision",
        "current_stage": "Position Papers",
        "notes": "Illegal dismissal and wage differential claims.",
        "created_at": NOW - timedelta(days=118),
    },
    {
        "case_title": "Santos Family v. Del Rosario Agricultural Holdings",
        "docket_number": "DARAB-25-031",
        "case_type": "DARAB",
        "court_agency": "DARAB Region III",
        "branch": "San Fernando, Pampanga",
        "client_name": "Santos Family",
        "opposing_party": "Del Rosario Agricultural Holdings",
        "status": "Active",
        "current_stage": "Mediation",
        "notes": "Agrarian dispute involving leasehold and possession.",
        "created_at": NOW - timedelta(days=112),
    },
    {
        "case_title": "Heirs of Mateo Dizon v. Ortega Farm Cooperative",
        "docket_number": "DARAB-24-217",
        "case_type": "DARAB",
        "court_agency": "DARAB Region IV-B",
        "branch": "Mamburao, Occidental Mindoro",
        "client_name": "Heirs of Mateo Dizon",
        "opposing_party": "Ortega Farm Cooperative",
        "status": "Archived",
        "current_stage": "Promulgation",
        "notes": "Closed agrarian matter retained for historical UI testing.",
        "created_at": NOW - timedelta(days=250),
    },
    {
        "case_title": "Maria Santos v. ABC Realty Development Corp.",
        "docket_number": "HSAC-24-204",
        "case_type": "HSAC",
        "court_agency": "HSAC NCR",
        "branch": "Adjudication Division A",
        "client_name": "Maria Santos",
        "opposing_party": "ABC Realty Development Corp.",
        "status": "Active",
        "current_stage": "Filed",
        "notes": "Existing real-estate complaint used by the mock extraction flow.",
        "created_at": NOW - timedelta(days=105),
    },
    {
        "case_title": "Jonathan Uy v. Prime Crest Estates Inc.",
        "docket_number": "HSAC-26-778",
        "case_type": "HSAC",
        "court_agency": "HSAC NCR",
        "branch": "Adjudication Division B",
        "client_name": "Jonathan Uy",
        "opposing_party": "Prime Crest Estates Inc.",
        "status": "Active",
        "current_stage": "Notice of Conference",
        "notes": "Buyer complaint involving delayed turnover and reimbursements.",
        "created_at": NOW - timedelta(days=88),
    },
    {
        "case_title": "Spouses Garcia v. City Civil Registrar of Antipolo",
        "docket_number": "LCR-25-014",
        "case_type": "LCR petitions",
        "court_agency": "RTC Antipolo",
        "branch": "Branch 73",
        "client_name": "Spouses Garcia",
        "opposing_party": "City Civil Registrar of Antipolo",
        "status": "Active",
        "current_stage": "Publication",
        "notes": "Petition for correction of entry in civil registry.",
        "created_at": NOW - timedelta(days=82),
    },
    {
        "case_title": "Ma. Elena Lopez v. Local Civil Registrar of Cebu City",
        "docket_number": "LCR-24-198",
        "case_type": "LCR petitions",
        "court_agency": "RTC Cebu City",
        "branch": "Branch 21",
        "client_name": "Ma. Elena Lopez",
        "opposing_party": "Local Civil Registrar of Cebu City",
        "status": "Completed",
        "current_stage": "Order Issued",
        "notes": "Completed petition retained for testing completed-state dashboards.",
        "created_at": NOW - timedelta(days=275),
    },
]

DOCUMENT_TYPES = [
    ("Complaint", "complaint", "pdf"),
    ("Motion", "motion", "pdf"),
    ("Order", "order", "pdf"),
    ("Notice of Hearing", "notice_of_hearing", "pdf"),
    ("Demand Letter", "demand_letter", "pdf"),
    ("Contract", "contract", "pdf"),
    ("Judicial Affidavit", "judicial_affidavit", "pdf"),
]

HEARING_PURPOSES = [
    ("Arraignment", time(8, 30)),
    ("Pre-Trial", time(9, 0)),
    ("Trial", time(10, 0)),
    ("Promulgation", time(14, 0)),
    ("Compliance", time(13, 30)),
]


def _slugify(value: str) -> str:
    cleaned = []
    for char in value.lower():
        if char.isalnum():
            cleaned.append(char)
        elif cleaned and cleaned[-1] != "_":
            cleaned.append("_")
    return "".join(cleaned).strip("_")


def _ensure_user(db: Session, *, name: str, role: str, email: str) -> User:
    user = db.query(User).filter(User.email == email).first()
    if user is not None:
        return user

    user = User(name=name, role=role, email=email)
    db.add(user)
    db.flush()
    return user


def _ensure_matter(db: Session, payload: dict) -> Matter:
    matter = db.query(Matter).filter(Matter.docket_number == payload["docket_number"]).first()
    if matter is not None:
        return matter

    matter = Matter(**payload)
    db.add(matter)
    db.flush()
    return matter


def _document_created_at(matter_created_at: datetime, offset_days: int) -> datetime:
    return matter_created_at + timedelta(days=offset_days)


def _build_document_rows(matter: Matter, matter_index: int, uploader_ids: list[int]) -> list[dict]:
    rows: list[dict] = []
    doc_count = 3 if matter_index < 10 else 4
    for doc_index in range(doc_count):
        doc_type, slug, extension = DOCUMENT_TYPES[(matter_index + doc_index) % len(DOCUMENT_TYPES)]
        created_at = _document_created_at(matter.created_at, 4 + doc_index * 9)
        filename = f"{matter.docket_number.lower()}_{slug}_{doc_index + 1}.{extension}".replace("/", "-")
        rows.append(
            {
                "original_filename": filename,
                "stored_filename": filename,
                "mime_type": "application/pdf",
                "file_size": 180_000 + (matter_index * 12_000) + (doc_index * 3_500),
                "storage_path": f"seed://{filename}",
                "uploaded_by_user_id": uploader_ids[(matter_index + doc_index) % len(uploader_ids)],
                "upload_status": "processed",
                "created_at": created_at,
                "document_type": doc_type,
                "extracted_case_title": matter.case_title,
                "extracted_docket_number": matter.docket_number,
                "extracted_party_names_json": json.dumps([matter.client_name, matter.opposing_party]),
                "ocr_text": (
                    f"{doc_type} for {matter.case_title}. "
                    f"Docket Number: {matter.docket_number}. "
                    f"Filed before {matter.court_agency} {matter.branch or ''}."
                ).strip(),
            }
        )
    return rows


def _ensure_document_bundle(db: Session, matter: Matter, payload: dict) -> None:
    document = db.query(Document).filter(Document.original_filename == payload["original_filename"]).first()
    if document is None:
        document = Document(
            original_filename=payload["original_filename"],
            stored_filename=payload["stored_filename"],
            mime_type=payload["mime_type"],
            file_size=payload["file_size"],
            storage_path=payload["storage_path"],
            uploaded_by_user_id=payload["uploaded_by_user_id"],
            upload_status=payload["upload_status"],
            created_at=payload["created_at"],
        )
        db.add(document)
        db.flush()

    if document.extraction is None:
        extraction = DocumentExtraction(
            document_id=document.id,
            ocr_text=payload["ocr_text"],
            document_type=payload["document_type"],
            extracted_case_title=payload["extracted_case_title"],
            extracted_docket_number=payload["extracted_docket_number"],
            extracted_party_names_json=payload["extracted_party_names_json"],
            extraction_version="mock-seed-v2",
            is_mocked=True,
            created_at=payload["created_at"],
        )
        db.add(extraction)

    link = (
        db.query(MatterDocumentLink)
        .filter(MatterDocumentLink.matter_id == matter.id, MatterDocumentLink.document_id == document.id)
        .first()
    )
    if link is None:
        db.add(
            MatterDocumentLink(
                matter_id=matter.id,
                document_id=document.id,
                link_source="seed",
                confidence_score=1.0,
                is_primary=payload["document_type"] in {"Complaint", "Notice of Hearing"},
                created_at=payload["created_at"],
            )
        )


def _hearing_specs(matter: Matter, matter_index: int) -> list[dict]:
    specs: list[dict] = []
    if matter_index % 2 == 0:
        purpose, hearing_time = HEARING_PURPOSES[matter_index % len(HEARING_PURPOSES)]
        specs.append(
            {
                "hearing_date": TODAY - timedelta(days=18 + matter_index),
                "hearing_time": hearing_time,
                "purpose": purpose,
                "status": "Concluded",
                "confirmation_status": "Seeded",
            }
        )
    if matter_index % 3 == 0:
        purpose, hearing_time = HEARING_PURPOSES[(matter_index + 1) % len(HEARING_PURPOSES)]
        specs.append(
            {
                "hearing_date": TODAY,
                "hearing_time": hearing_time,
                "purpose": purpose,
                "status": "Scheduled",
                "confirmation_status": "Seeded",
            }
        )
    if matter_index % 4 != 1:
        purpose, hearing_time = HEARING_PURPOSES[(matter_index + 2) % len(HEARING_PURPOSES)]
        specs.append(
            {
                "hearing_date": TODAY + timedelta(days=11 + matter_index),
                "hearing_time": hearing_time,
                "purpose": purpose,
                "status": "Scheduled",
                "confirmation_status": "Confirmed",
            }
        )
    return specs


def _ensure_hearing(db: Session, matter: Matter, payload: dict) -> None:
    hearing = (
        db.query(Hearing)
        .filter(
            Hearing.matter_id == matter.id,
            Hearing.hearing_date == payload["hearing_date"],
            Hearing.purpose == payload["purpose"],
        )
        .first()
    )
    if hearing is not None:
        return

    db.add(
        Hearing(
            matter_id=matter.id,
            hearing_date=payload["hearing_date"],
            hearing_time=payload["hearing_time"],
            purpose=payload["purpose"],
            location=f"{matter.court_agency} {matter.branch or ''}".strip(),
            status=payload["status"],
            confirmation_status=payload["confirmation_status"],
            created_at=datetime.combine(payload["hearing_date"], payload["hearing_time"] or time(8, 0)),
            updated_at=datetime.combine(payload["hearing_date"], payload["hearing_time"] or time(8, 0)),
        )
    )


def _ensure_stage_history(db: Session, matter: Matter, user_id: int) -> None:
    existing = db.query(StageHistory).filter(StageHistory.matter_id == matter.id).first()
    if existing is not None:
        return

    db.add(
        StageHistory(
            matter_id=matter.id,
            stage_name=matter.current_stage,
            changed_by_user_id=user_id,
            change_source="seed",
            created_at=matter.created_at + timedelta(days=1),
        )
    )


def seed_demo_data(db: Session) -> None:
    admin = _ensure_user(
        db,
        name="Atty. Mara Santos",
        role="Admin / Owner-Lawyer",
        email="mara@example.local",
    )
    secretary = _ensure_user(
        db,
        name="Lina Reyes",
        role="Secretary",
        email="lina@example.local",
    )
    associate = _ensure_user(
        db,
        name="Atty. Paolo Mendoza",
        role="Associate Lawyer",
        email="paolo@example.local",
    )

    uploader_ids = [admin.id, secretary.id, associate.id]

    for matter_index, payload in enumerate(MATTER_SEED):
        matter = _ensure_matter(db, payload)
        stage_user_id = uploader_ids[matter_index % len(uploader_ids)]
        _ensure_stage_history(db, matter, stage_user_id)

        for document_payload in _build_document_rows(matter, matter_index, uploader_ids):
            _ensure_document_bundle(db, matter, document_payload)

        for hearing_payload in _hearing_specs(matter, matter_index):
            _ensure_hearing(db, matter, hearing_payload)

    db.commit()
