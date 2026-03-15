import app.db.base  # noqa: F401
from sqlalchemy.orm import Session

from app.db.session import engine
from app.models.base import Base
from app.seed.seed_data import seed_demo_data


def init_db() -> None:
    Base.metadata.create_all(bind=engine)


def init_and_seed(db: Session) -> None:
    init_db()
    seed_demo_data(db)
