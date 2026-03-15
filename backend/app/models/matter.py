from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Matter(Base):
    __tablename__ = "matters"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    case_title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    docket_number: Mapped[Optional[str]] = mapped_column(String(120), nullable=True, index=True)
    case_type: Mapped[Optional[str]] = mapped_column(String(120), nullable=True)
    court_agency: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    branch: Mapped[Optional[str]] = mapped_column(String(120), nullable=True)
    client_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    opposing_party: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    status: Mapped[str] = mapped_column(String(120), default="Active", nullable=False)
    current_stage: Mapped[str] = mapped_column(String(120), default="Filed", nullable=False)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )

    documents = relationship("MatterDocumentLink", back_populates="matter", cascade="all, delete-orphan")
    hearings = relationship("Hearing", back_populates="matter", cascade="all, delete-orphan")
