from __future__ import annotations

from datetime import date, datetime, time
from typing import Optional

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Integer, String, Text, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class DocumentExtraction(Base):
    __tablename__ = "document_extractions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id"), nullable=False, unique=True)
    ocr_text: Mapped[str] = mapped_column(Text, nullable=False)
    document_type: Mapped[Optional[str]] = mapped_column(String(120), nullable=True)
    extracted_case_title: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    extracted_docket_number: Mapped[Optional[str]] = mapped_column(String(120), nullable=True)
    extracted_party_names_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    extracted_hearing_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    extracted_hearing_time: Mapped[Optional[time]] = mapped_column(Time, nullable=True)
    extracted_hearing_purpose: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    extraction_version: Mapped[str] = mapped_column(String(50), default="mock-v1", nullable=False)
    is_mocked: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    document = relationship("Document", back_populates="extraction")
