from __future__ import annotations

from datetime import date, time

from sqlalchemy.orm import Session

from app.models.hearing import Hearing
from app.models.matter import Matter
from app.models.matter_document_link import MatterDocumentLink
from app.models.stage_history import StageHistory
from app.models.user import User


def seed_demo_data(db: Session) -> None:
    if db.query(User).count() > 0:
        return

    admin = User(name="Atty. Mara Santos", role="Admin / Owner-Lawyer", email="mara@example.local")
    secretary = User(name="Lina Reyes", role="Secretary", email="lina@example.local")
    db.add_all([admin, secretary])
    db.flush()

    matters = [
        Matter(
            case_title="People of the Philippines v. Juan Dela Cruz",
            docket_number="CR-24-019",
            case_type="Criminal",
            court_agency="RTC Manila",
            branch="Branch 34",
            client_name="People of the Philippines",
            opposing_party="Juan Dela Cruz",
            status="Active",
            current_stage="Pre-trial",
            notes="Primary seed matter for hearing notice uploads.",
        ),
        Matter(
            case_title="Maria Santos v. ABC Realty Development Corp.",
            docket_number="HSAC-24-204",
            case_type="HSAC / Real Estate",
            court_agency="HSAC NCR",
            branch="Adjudication Division A",
            client_name="Maria Santos",
            opposing_party="ABC Realty Development Corp.",
            status="Active",
            current_stage="Filed",
            notes="Seed matter used for real estate complaints.",
        ),
        Matter(
            case_title="Pedro Cruz v. North Harbor Logistics",
            docket_number="NLRC-24-118",
            case_type="Labor",
            court_agency="NLRC NCR",
            branch="NCR Case Room",
            client_name="Pedro Cruz",
            opposing_party="North Harbor Logistics",
            status="Active",
            current_stage="Mandatory conference",
            notes="Labor matter used for a no-hearing upload path.",
        ),
    ]
    db.add_all(matters)
    db.flush()

    db.add_all(
        [
            StageHistory(matter_id=matters[0].id, stage_name="Pre-trial", changed_by_user_id=admin.id, change_source="seed"),
            StageHistory(matter_id=matters[1].id, stage_name="Filed", changed_by_user_id=admin.id, change_source="seed"),
            StageHistory(matter_id=matters[2].id, stage_name="Mandatory conference", changed_by_user_id=secretary.id, change_source="seed"),
        ]
    )

    db.add(
        Hearing(
            matter_id=matters[0].id,
            hearing_date=date(2026, 4, 18),
            hearing_time=time(9, 0),
            purpose="Pre-trial conference",
            location="RTC Manila Branch 34",
            status="Scheduled",
            confirmation_status="Seeded",
        )
    )

    db.commit()
