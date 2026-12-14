from __future__ import annotations

import json
from datetime import date, datetime, time, timedelta
from typing import Any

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

DOCUMENT_FILENAME_PREFIX = {
    "Complaint": "complaint_affidavit",
    "Motion": "motion_extension",
    "Order": "order_setting",
    "Notice of Hearing": "notice_of_hearing",
    "Demand Letter": "demand_letter",
    "Contract": "contract_review",
    "Judicial Affidavit": "judicial_affidavit",
    "Annex": "annex_exhibits",
}


def _happy(
    seed_key: str,
    *,
    case_title: str,
    docket_number: str | None,
    case_type: str,
    court_agency: str,
    branch: str,
    client_name: str,
    opposing_party: str,
    status: str,
    current_stage: str,
    created_days_ago: int,
    documents: list[str],
    hearings: list[dict[str, Any]] | None = None,
    note: str = "",
) -> dict[str, Any]:
    return {
        "seed_key": seed_key,
        "bucket": "Happy Path",
        "case_title": case_title,
        "docket_number": docket_number,
        "case_type": case_type,
        "court_agency": court_agency,
        "branch": branch,
        "client_name": client_name,
        "opposing_party": opposing_party,
        "status": status,
        "current_stage": current_stage,
        "created_at": NOW - timedelta(days=created_days_ago),
        "documents": documents,
        "hearings": hearings or [],
        "note": note or "Routine successful matter used for standard workflow validation.",
    }


def _busy(
    seed_key: str,
    *,
    case_title: str,
    docket_number: str | None,
    case_type: str,
    court_agency: str,
    branch: str,
    client_name: str,
    opposing_party: str,
    status: str,
    current_stage: str,
    created_days_ago: int,
    documents: list[str],
    hearings: list[dict[str, Any]],
    note: str = "",
) -> dict[str, Any]:
    return {
        "seed_key": seed_key,
        "bucket": "Busy Office",
        "case_title": case_title,
        "docket_number": docket_number,
        "case_type": case_type,
        "court_agency": court_agency,
        "branch": branch,
        "client_name": client_name,
        "opposing_party": opposing_party,
        "status": status,
        "current_stage": current_stage,
        "created_at": NOW - timedelta(days=created_days_ago),
        "documents": documents,
        "hearings": hearings,
        "note": note or "High-activity matter used to simulate an active law-office dashboard.",
    }


def _edge(
    seed_key: str,
    *,
    case_title: str,
    docket_number: str | None,
    case_type: str,
    court_agency: str,
    branch: str,
    client_name: str,
    opposing_party: str,
    status: str,
    current_stage: str,
    created_days_ago: int,
    documents: list[str],
    hearings: list[dict[str, Any]] | None = None,
    note: str = "",
) -> dict[str, Any]:
    return {
        "seed_key": seed_key,
        "bucket": "Edge Case",
        "case_title": case_title,
        "docket_number": docket_number,
        "case_type": case_type,
        "court_agency": court_agency,
        "branch": branch,
        "client_name": client_name,
        "opposing_party": opposing_party,
        "status": status,
        "current_stage": current_stage,
        "created_at": NOW - timedelta(days=created_days_ago),
        "documents": documents,
        "hearings": hearings or [],
        "note": note or "Edge-case matter used to test ambiguous or incomplete UI states.",
    }


MATTER_BLUEPRINTS = [
    _happy(
        "HP01",
        case_title="People of the Philippines v. Juan Dela Cruz",
        docket_number="CR-24-019",
        case_type="Criminal",
        court_agency="RTC Manila",
        branch="Branch 34",
        client_name="People of the Philippines",
        opposing_party="Juan Dela Cruz",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=240,
        documents=["Complaint", "Notice of Hearing"],
        hearings=[{"offset_days": 7, "purpose": "Pre-Trial", "status": "Scheduled", "confirmation_status": "Confirmed"}],
    ),
    _happy(
        "HP02",
        case_title="People of the Philippines v. Andrea Santos",
        docket_number="CR-25-041",
        case_type="Criminal",
        court_agency="RTC Pasay",
        branch="Branch 112",
        client_name="People of the Philippines",
        opposing_party="Andrea Santos",
        status="Active",
        current_stage="Arraignment",
        created_days_ago=225,
        documents=["Complaint", "Motion"],
        hearings=[{"offset_days": 0, "purpose": "Arraignment", "status": "Scheduled", "confirmation_status": "Seeded"}],
    ),
    _happy(
        "HP03",
        case_title="ABC Realty Development Corp. v. Michael Reyes",
        docket_number="CV-25-441",
        case_type="Civil",
        court_agency="RTC Makati",
        branch="Branch 137",
        client_name="ABC Realty Development Corp.",
        opposing_party="Michael Reyes",
        status="Active",
        current_stage="Trial",
        created_days_ago=210,
        documents=["Complaint", "Judicial Affidavit"],
        hearings=[{"offset_days": 14, "purpose": "Trial", "status": "Scheduled", "confirmation_status": "Confirmed"}],
    ),
    _happy(
        "HP04",
        case_title="Garcia v. ABC Manufacturing",
        docket_number="NLRC-25-204",
        case_type="Labor",
        court_agency="NLRC NCR",
        branch="NCR Arbitration Branch IV",
        client_name="Rogelio Garcia",
        opposing_party="ABC Manufacturing",
        status="For Decision",
        current_stage="Submitted for Decision",
        created_days_ago=198,
        documents=["Complaint", "Motion"],
        hearings=[{"offset_days": -12, "purpose": "Compliance", "status": "Concluded", "confirmation_status": "Seeded"}],
    ),
    _happy(
        "HP05",
        case_title="Bautista v. Del Rosario Agricultural Holdings",
        docket_number="DARAB-25-031",
        case_type="DARAB",
        court_agency="DARAB Region III",
        branch="San Fernando, Pampanga",
        client_name="Bautista Family",
        opposing_party="Del Rosario Agricultural Holdings",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=190,
        documents=["Complaint", "Notice of Hearing"],
        hearings=[{"offset_days": 10, "purpose": "Pre-Trial", "status": "Scheduled", "confirmation_status": "Confirmed"}],
    ),
    _happy(
        "HP06",
        case_title="Estate of Roberto Mendoza",
        docket_number="SP-25-052",
        case_type="Special Proceedings",
        court_agency="RTC Pasig",
        branch="Branch 68",
        client_name="Lucia Mendoza",
        opposing_party="Unknown Heirs",
        status="Active",
        current_stage="Compliance",
        created_days_ago=178,
        documents=["Motion"],
        hearings=[{"offset_days": 0, "purpose": "Compliance", "status": "Scheduled", "confirmation_status": "Seeded"}],
    ),
    _happy(
        "HP07",
        case_title="Maria Santos v. ABC Realty Development Corp.",
        docket_number="HSAC-24-204",
        case_type="HSAC",
        court_agency="HSAC NCR",
        branch="Adjudication Division A",
        client_name="Maria Santos",
        opposing_party="ABC Realty Development Corp.",
        status="Active",
        current_stage="Filed",
        created_days_ago=170,
        documents=["Complaint"],
        hearings=[{"offset_days": 18, "purpose": "Pre-Trial", "status": "Scheduled", "confirmation_status": "Confirmed"}],
    ),
    _happy(
        "HP08",
        case_title="Spouses Garcia v. City Civil Registrar of Antipolo",
        docket_number="LCR-25-014",
        case_type="LCR petitions",
        court_agency="RTC Antipolo",
        branch="Branch 73",
        client_name="Spouses Garcia",
        opposing_party="City Civil Registrar of Antipolo",
        status="Active",
        current_stage="Publication",
        created_days_ago=158,
        documents=["Motion"],
        hearings=[{"offset_days": 3, "purpose": "Compliance", "status": "Scheduled", "confirmation_status": "Confirmed"}],
    ),
    _happy(
        "HP09",
        case_title="People of the Philippines v. Ramon Villanueva",
        docket_number="CR-25-118",
        case_type="Criminal",
        court_agency="RTC Quezon City",
        branch="Branch 89",
        client_name="People of the Philippines",
        opposing_party="Ramon Villanueva",
        status="Active",
        current_stage="Arraignment",
        created_days_ago=150,
        documents=["Complaint"],
    ),
    _happy(
        "HP10",
        case_title="Jonathan Uy v. Prime Crest Estates Inc.",
        docket_number="HSAC-26-778",
        case_type="HSAC",
        court_agency="HSAC NCR",
        branch="Adjudication Division B",
        client_name="Jonathan Uy",
        opposing_party="Prime Crest Estates Inc.",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=146,
        documents=["Notice of Hearing"],
    ),
    _happy(
        "HP11",
        case_title="Pedro Cruz v. North Harbor Logistics",
        docket_number="NLRC-24-118",
        case_type="Labor",
        court_agency="NLRC NCR",
        branch="NCR Case Room",
        client_name="Pedro Cruz",
        opposing_party="North Harbor Logistics",
        status="Active",
        current_stage="Trial",
        created_days_ago=142,
        documents=["Judicial Affidavit"],
    ),
    _happy(
        "HP12",
        case_title="Luzviminda Torres v. Golden Palm Manufacturing",
        docket_number="NLRC-25-219",
        case_type="Labor",
        court_agency="NLRC Region IV-A",
        branch="Lipa City",
        client_name="Luzviminda Torres",
        opposing_party="Golden Palm Manufacturing",
        status="For Decision",
        current_stage="Submitted for Decision",
        created_days_ago=138,
        documents=["Motion"],
    ),
    _happy(
        "HP13",
        case_title="Ana Reyes v. Silver Heights Development Corp.",
        docket_number="CV-25-517",
        case_type="Civil",
        court_agency="RTC Makati",
        branch="Branch 61",
        client_name="Ana Reyes",
        opposing_party="Silver Heights Development Corp.",
        status="Active",
        current_stage="Trial",
        created_days_ago=132,
        documents=["Complaint"],
    ),
    _happy(
        "HP14",
        case_title="Santos Family v. Ortega Farm Cooperative",
        docket_number="DARAB-24-217",
        case_type="DARAB",
        court_agency="DARAB Region IV-B",
        branch="Mamburao, Occidental Mindoro",
        client_name="Santos Family",
        opposing_party="Ortega Farm Cooperative",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=126,
        documents=["Complaint"],
    ),
    _happy(
        "HP15",
        case_title="Ma. Elena Lopez v. Local Civil Registrar of Cebu City",
        docket_number="LCR-24-198",
        case_type="LCR petitions",
        court_agency="RTC Cebu City",
        branch="Branch 21",
        client_name="Ma. Elena Lopez",
        opposing_party="Local Civil Registrar of Cebu City",
        status="Completed",
        current_stage="Submitted for Decision",
        created_days_ago=120,
        documents=["Motion"],
    ),
    _happy(
        "HP16",
        case_title="People of the Philippines v. Noel Fernandez",
        docket_number="CR-26-090",
        case_type="Criminal",
        court_agency="RTC Bacoor",
        branch="Branch 19",
        client_name="People of the Philippines",
        opposing_party="Noel Fernandez",
        status="Active",
        current_stage="Arraignment",
        created_days_ago=114,
        documents=["Judicial Affidavit"],
    ),
    _happy(
        "HP17",
        case_title="Harbor View Condominium Corp. v. Reyes Family",
        docket_number="HSAC-25-318",
        case_type="HSAC",
        court_agency="HSAC Region IV-A",
        branch="Adjudication Division C",
        client_name="Harbor View Condominium Corp.",
        opposing_party="Reyes Family",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=108,
        documents=["Complaint"],
    ),
    _happy(
        "HP18",
        case_title="In Re Petition of Carla Mendoza for Change of First Name",
        docket_number="SP-26-011",
        case_type="Special Proceedings",
        court_agency="RTC San Pablo",
        branch="Branch 32",
        client_name="Carla Mendoza",
        opposing_party="Office of the Solicitor General",
        status="Active",
        current_stage="Compliance",
        created_days_ago=102,
        documents=["Motion"],
    ),
    _happy(
        "HP19",
        case_title="Republic Bank v. Spouses Lim",
        docket_number="CV-26-155",
        case_type="Civil",
        court_agency="RTC Pasig",
        branch="Branch 159",
        client_name="Republic Bank",
        opposing_party="Spouses Lim",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=96,
        documents=["Complaint"],
    ),
    _happy(
        "HP20",
        case_title="People of the Philippines v. Jennifer Solis",
        docket_number="CR-26-188",
        case_type="Criminal",
        court_agency="RTC Caloocan",
        branch="Branch 124",
        client_name="People of the Philippines",
        opposing_party="Jennifer Solis",
        status="Active",
        current_stage="Trial",
        created_days_ago=90,
        documents=["Notice of Hearing"],
    ),
    _busy(
        "BO01",
        case_title="People of the Philippines v. Ernesto Salazar",
        docket_number="CR-25-222",
        case_type="Criminal",
        court_agency="RTC Manila",
        branch="Branch 26",
        client_name="People of the Philippines",
        opposing_party="Ernesto Salazar",
        status="Active",
        current_stage="Trial",
        created_days_ago=88,
        documents=["Complaint", "Order", "Notice of Hearing"],
        hearings=[
            {"offset_days": -9, "purpose": "Arraignment", "status": "Concluded", "confirmation_status": "Seeded"},
            {"offset_days": 11, "purpose": "Trial", "status": "Scheduled", "confirmation_status": "Confirmed"},
        ],
    ),
    _busy(
        "BO02",
        case_title="Rosalinda Cruz v. Metro Build Corp.",
        docket_number="CV-25-612",
        case_type="Civil",
        court_agency="RTC Quezon City",
        branch="Branch 80",
        client_name="Rosalinda Cruz",
        opposing_party="Metro Build Corp.",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=84,
        documents=["Complaint", "Motion", "Order"],
        hearings=[
            {"offset_days": 0, "purpose": "Pre-Trial", "status": "Scheduled", "confirmation_status": "Seeded"},
            {"offset_days": 22, "purpose": "Compliance", "status": "Scheduled", "confirmation_status": "Confirmed"},
        ],
    ),
    _busy(
        "BO03",
        case_title="Javier v. BluePeak Electronics",
        docket_number="NLRC-26-044",
        case_type="Labor",
        court_agency="NLRC NCR",
        branch="NCR Arbitration Branch VI",
        client_name="Mario Javier",
        opposing_party="BluePeak Electronics",
        status="Active",
        current_stage="Trial",
        created_days_ago=80,
        documents=["Demand Letter", "Motion", "Annex"],
        hearings=[
            {"offset_days": -14, "purpose": "Compliance", "status": "Concluded", "confirmation_status": "Seeded"},
            {"offset_days": 6, "purpose": "Trial", "status": "Scheduled", "confirmation_status": "Confirmed"},
        ],
    ),
    _busy(
        "BO04",
        case_title="Ramos Farmers Association v. Haciendera Lopez",
        docket_number="DARAB-26-118",
        case_type="DARAB",
        court_agency="DARAB Region IV-A",
        branch="Lucena Field Office",
        client_name="Ramos Farmers Association",
        opposing_party="Haciendera Lopez",
        status="Active",
        current_stage="Compliance",
        created_days_ago=76,
        documents=["Complaint", "Order", "Annex"],
        hearings=[
            {"offset_days": 0, "purpose": "Compliance", "status": "Scheduled", "confirmation_status": "Seeded"},
            {"offset_days": 19, "purpose": "Trial", "status": "Scheduled", "confirmation_status": "Confirmed"},
        ],
    ),
    _busy(
        "BO05",
        case_title="Velasco v. Suncrest Residences Inc.",
        docket_number="HSAC-26-402",
        case_type="HSAC",
        court_agency="HSAC NCR",
        branch="Adjudication Division D",
        client_name="Lorenzo Velasco",
        opposing_party="Suncrest Residences Inc.",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=72,
        documents=["Complaint", "Notice of Hearing", "Annex"],
        hearings=[
            {"offset_days": -7, "purpose": "Compliance", "status": "Concluded", "confirmation_status": "Seeded"},
            {"offset_days": 12, "purpose": "Pre-Trial", "status": "Scheduled", "confirmation_status": "Confirmed"},
        ],
    ),
    _busy(
        "BO06",
        case_title="Estate of Vicente Navarro",
        docket_number="SP-26-066",
        case_type="Special Proceedings",
        court_agency="RTC Las Pinas",
        branch="Branch 255",
        client_name="Angela Navarro",
        opposing_party="Unknown Heirs",
        status="Active",
        current_stage="Compliance",
        created_days_ago=68,
        documents=["Motion", "Order", "Annex"],
        hearings=[{"offset_days": 0, "purpose": "Compliance", "status": "Scheduled", "confirmation_status": "Seeded"}],
    ),
    _busy(
        "BO07",
        case_title="Spouses Dizon v. Local Civil Registrar of Caloocan",
        docket_number="LCR-26-027",
        case_type="LCR petitions",
        court_agency="RTC Caloocan",
        branch="Branch 121",
        client_name="Spouses Dizon",
        opposing_party="Local Civil Registrar of Caloocan",
        status="Active",
        current_stage="Publication",
        created_days_ago=64,
        documents=["Motion", "Order", "Annex"],
        hearings=[{"offset_days": 16, "purpose": "Compliance", "status": "Scheduled", "confirmation_status": "Confirmed"}],
    ),
    _busy(
        "BO08",
        case_title="People of the Philippines v. Teresa Ong",
        docket_number="CR-26-244",
        case_type="Criminal",
        court_agency="RTC Cebu City",
        branch="Branch 9",
        client_name="People of the Philippines",
        opposing_party="Teresa Ong",
        status="Active",
        current_stage="Arraignment",
        created_days_ago=60,
        documents=["Complaint", "Notice of Hearing", "Motion"],
        hearings=[{"offset_days": -3, "purpose": "Arraignment", "status": "Concluded", "confirmation_status": "Seeded"}],
    ),
    _busy(
        "BO09",
        case_title="Benitez v. Coastal Shipping Services",
        docket_number="NLRC-26-099",
        case_type="Labor",
        court_agency="NLRC Region VII",
        branch="Cebu Arbitration Branch",
        client_name="Leila Benitez",
        opposing_party="Coastal Shipping Services",
        status="Active",
        current_stage="Trial",
        created_days_ago=56,
        documents=["Demand Letter", "Order", "Annex"],
        hearings=[{"offset_days": 0, "purpose": "Trial", "status": "Scheduled", "confirmation_status": "Seeded"}],
    ),
    _busy(
        "BO10",
        case_title="Delta Land Inc. v. Paredes Family",
        docket_number="CV-26-511",
        case_type="Civil",
        court_agency="RTC Davao City",
        branch="Branch 14",
        client_name="Delta Land Inc.",
        opposing_party="Paredes Family",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=52,
        documents=["Complaint", "Motion", "Notice of Hearing"],
        hearings=[{"offset_days": 24, "purpose": "Pre-Trial", "status": "Scheduled", "confirmation_status": "Confirmed"}],
    ),
    _edge(
        "ED01",
        case_title="Dela Cruz v. Santos",
        docket_number="CV-26-301",
        case_type="Civil",
        court_agency="RTC Quezon City",
        branch="Branch 95",
        client_name="Marco Dela Cruz",
        opposing_party="Rafael Santos",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=48,
        documents=["Motion"],
        hearings=[{"offset_days": 5, "purpose": "Pre-Trial", "status": "Scheduled", "confirmation_status": "Confirmed"}],
        note="Similar-title test record paired with Dela Cruz v. Santos Jr. for matter suggestion review.",
    ),
    _edge(
        "ED02",
        case_title="Dela Cruz v. Santos Jr.",
        docket_number="CV-26-302",
        case_type="Civil",
        court_agency="RTC Quezon City",
        branch="Branch 95",
        client_name="Marco Dela Cruz",
        opposing_party="Rafael Santos Jr.",
        status="Active",
        current_stage="Pre-Trial",
        created_days_ago=46,
        documents=["Notice of Hearing"],
        hearings=[{"offset_days": 9, "purpose": "Pre-Trial", "status": "Scheduled", "confirmation_status": "Seeded", "hearing_time": None}],
        note="Similar-title test record with intentionally missing hearing time.",
    ),
    _edge(
        "ED03",
        case_title="In Re Petition for Correction of Entry of Miguel Herrera",
        docket_number=None,
        case_type="LCR petitions",
        court_agency="RTC San Jose del Monte",
        branch="Branch 84",
        client_name="Miguel Herrera",
        opposing_party="Local Civil Registrar of San Jose del Monte",
        status="Active",
        current_stage="Filed",
        created_days_ago=42,
        documents=["Motion"],
        note="No docket number assigned yet; used to test incomplete registry data.",
    ),
    _edge(
        "ED04",
        case_title="ABC Realty Development Corp. v. Reyes Brothers Construction",
        docket_number="CV-26-410",
        case_type="Civil",
        court_agency="RTC Makati",
        branch="Branch 62",
        client_name="ABC Realty Development Corp.",
        opposing_party="Reyes Brothers Construction",
        status="Active",
        current_stage="Trial",
        created_days_ago=38,
        documents=["Notice of Hearing"],
        note="Extraction-review edge case where similarly named matters may suggest the wrong file destination.",
    ),
    _edge(
        "ED05",
        case_title="North Harbor Logistics v. Pedro Cruz Settlement",
        docket_number="NLRC-26-501",
        case_type="Labor",
        court_agency="NLRC NCR",
        branch="NCR Arbitration Branch II",
        client_name="North Harbor Logistics",
        opposing_party="Pedro Cruz",
        status="Active",
        current_stage="Demand Stage",
        created_days_ago=34,
        documents=["Demand Letter"],
        note="Document-only matter with no detected hearing, used to test non-hearing UI paths.",
    ),
]


def _slugify(value: str) -> str:
    cleaned: list[str] = []
    for char in value.lower():
        if char.isalnum():
            cleaned.append(char)
        elif cleaned and cleaned[-1] != "_":
            cleaned.append("_")
    return "".join(cleaned).strip("_")


def _party_suffix(matter: dict[str, Any]) -> str:
    source = matter["opposing_party"] or matter["client_name"] or matter["case_title"]
    return _slugify(source).split("_")[-1]


def _note_text(matter: dict[str, Any]) -> str:
    return f"{matter['note']} Dataset bucket: {matter['bucket']}. Seed Ref: {matter['seed_key']}."


def _ensure_user(db: Session, *, name: str, role: str, email: str) -> User:
    user = db.query(User).filter(User.email == email).first()
    if user is not None:
        return user

    user = User(name=name, role=role, email=email)
    db.add(user)
    db.flush()
    return user


def _find_matter(db: Session, matter: dict[str, Any]) -> Matter | None:
    docket_number = matter["docket_number"]
    if docket_number:
        existing = db.query(Matter).filter(Matter.docket_number == docket_number).first()
        if existing is not None:
            return existing

    return db.query(Matter).filter(Matter.case_title == matter["case_title"]).first()


def _ensure_matter(db: Session, matter: dict[str, Any]) -> Matter:
    record = _find_matter(db, matter)
    payload = {
        "case_title": matter["case_title"],
        "docket_number": matter["docket_number"],
        "case_type": matter["case_type"],
        "court_agency": matter["court_agency"],
        "branch": matter["branch"],
        "client_name": matter["client_name"],
        "opposing_party": matter["opposing_party"],
        "status": matter["status"],
        "current_stage": matter["current_stage"],
        "notes": _note_text(matter),
        "created_at": matter["created_at"],
    }
    if record is None:
        record = Matter(**payload)
        db.add(record)
        db.flush()
        return record

    for key, value in payload.items():
        setattr(record, key, value)
    db.flush()
    return record


def _document_created_at(matter_created_at: datetime, index: int) -> datetime:
    return matter_created_at + timedelta(days=3 + (index * 4))


def _document_payloads(matter: dict[str, Any], matter_record: Matter, uploader_ids: list[int], matter_index: int) -> list[dict[str, Any]]:
    payloads: list[dict[str, Any]] = []
    suffix = _party_suffix(matter)
    docket_part = _slugify(matter["docket_number"] or matter["seed_key"])

    for document_index, document_type in enumerate(matter["documents"], start=1):
        prefix = DOCUMENT_FILENAME_PREFIX[document_type]
        filename = f"{prefix}_{suffix}_{docket_part}.pdf"
        if document_index > 1:
            filename = f"{prefix}_{suffix}_{docket_part}_{document_index}.pdf"
        created_at = _document_created_at(matter_record.created_at, document_index)
        payloads.append(
            {
                "original_filename": filename,
                "stored_filename": filename,
                "mime_type": "application/pdf",
                "file_size": 160_000 + (matter_index * 9_000) + (document_index * 7_500),
                "storage_path": f"seed://{filename}",
                "uploaded_by_user_id": uploader_ids[(matter_index + document_index) % len(uploader_ids)],
                "upload_status": "processed",
                "created_at": created_at,
                "document_type": document_type,
                "extracted_case_title": matter["case_title"],
                "extracted_docket_number": matter["docket_number"],
                "extracted_party_names_json": json.dumps([matter["client_name"], matter["opposing_party"]]),
                "ocr_text": (
                    f"{document_type} related to {matter['case_title']}. "
                    f"Docket Number: {matter['docket_number'] or 'TBD'}. "
                    f"Before {matter['court_agency']} {matter['branch']}."
                ),
            }
        )
    return payloads


def _ensure_document_bundle(db: Session, matter_record: Matter, payload: dict[str, Any]) -> Document:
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
        db.add(
            DocumentExtraction(
                document_id=document.id,
                ocr_text=payload["ocr_text"],
                document_type=payload["document_type"],
                extracted_case_title=payload["extracted_case_title"],
                extracted_docket_number=payload["extracted_docket_number"],
                extracted_party_names_json=payload["extracted_party_names_json"],
                extraction_version="mock-seed-v3",
                is_mocked=True,
                created_at=payload["created_at"],
            )
        )

    link = (
        db.query(MatterDocumentLink)
        .filter(MatterDocumentLink.matter_id == matter_record.id, MatterDocumentLink.document_id == document.id)
        .first()
    )
    if link is None:
        db.add(
            MatterDocumentLink(
                matter_id=matter_record.id,
                document_id=document.id,
                link_source="seed",
                confidence_score=1.0,
                is_primary=payload["document_type"] in {"Complaint", "Notice of Hearing", "Demand Letter"},
                created_at=payload["created_at"],
            )
        )

    return document


def _ensure_stage_history(db: Session, matter_record: Matter, user_id: int) -> None:
    existing = db.query(StageHistory).filter(StageHistory.matter_id == matter_record.id).first()
    if existing is not None:
        return

    db.add(
        StageHistory(
            matter_id=matter_record.id,
            stage_name=matter_record.current_stage,
            changed_by_user_id=user_id,
            change_source="seed",
            created_at=matter_record.created_at + timedelta(days=1),
        )
    )


def _hearing_payloads(matter: dict[str, Any], document_ids: list[int]) -> list[dict[str, Any]]:
    hearing_document_id = document_ids[0] if document_ids else None
    payloads: list[dict[str, Any]] = []
    for index, hearing in enumerate(matter["hearings"]):
        hearing_time = hearing.get("hearing_time")
        if "hearing_time" not in hearing:
            purpose = hearing["purpose"]
            hearing_time = {
                "Arraignment": time(8, 30),
                "Pre-Trial": time(9, 0),
                "Trial": time(10, 0),
                "Promulgation": time(13, 30),
                "Compliance": time(14, 0),
            }.get(purpose)
        payloads.append(
            {
                "document_id": hearing_document_id if index == 0 else None,
                "hearing_date": TODAY + timedelta(days=hearing["offset_days"]),
                "hearing_time": hearing_time,
                "purpose": hearing["purpose"],
                "status": hearing["status"],
                "confirmation_status": hearing["confirmation_status"],
            }
        )
    return payloads


def _ensure_hearing(db: Session, matter_record: Matter, payload: dict[str, Any]) -> None:
    hearing = (
        db.query(Hearing)
        .filter(
            Hearing.matter_id == matter_record.id,
            Hearing.hearing_date == payload["hearing_date"],
            Hearing.purpose == payload["purpose"],
        )
        .first()
    )
    if hearing is not None:
        return

    created_at = datetime.combine(payload["hearing_date"], payload["hearing_time"] or time(8, 0))
    db.add(
        Hearing(
            matter_id=matter_record.id,
            document_id=payload["document_id"],
            hearing_date=payload["hearing_date"],
            hearing_time=payload["hearing_time"],
            purpose=payload["purpose"],
            location=f"{matter_record.court_agency} {matter_record.branch}".strip(),
            status=payload["status"],
            confirmation_status=payload["confirmation_status"],
            created_at=created_at,
            updated_at=created_at,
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

    for matter_index, matter in enumerate(MATTER_BLUEPRINTS):
        matter_record = _ensure_matter(db, matter)
        _ensure_stage_history(db, matter_record, uploader_ids[matter_index % len(uploader_ids)])

        document_ids: list[int] = []
        for document_payload in _document_payloads(matter, matter_record, uploader_ids, matter_index):
            document = _ensure_document_bundle(db, matter_record, document_payload)
            document_ids.append(document.id)

        for hearing_payload in _hearing_payloads(matter, document_ids):
            _ensure_hearing(db, matter_record, hearing_payload)

    db.commit()
