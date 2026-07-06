from __future__ import annotations

"""
WebsitePulseAI SSL Check Model

Stores SSL certificate monitoring results.

Author: Ayush
Project: WebsitePulseAI
"""

import uuid
from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.database.models.website import Website


class SSLCheck(Base):
    """
    SSL certificate monitoring history.
    """

    __tablename__ = "ssl_checks"

    # ============================================================
    # Primary Key
    # ============================================================

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        comment="Unique UUID of the SSL check.",
    )

    # ============================================================
    # Website
    # ============================================================

    website_id: Mapped[str] = mapped_column(
        ForeignKey("websites.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Associated website.",
    )

    # ============================================================
    # SSL Information
    # ============================================================

    checked_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        comment="Time when SSL certificate was checked.",
    )

    issuer: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
        comment="Certificate issuer.",
    )

    subject: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
        comment="Certificate subject.",
    )

    expires_at: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
        comment="Certificate expiration date.",
    )

    days_remaining: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
        comment="Days until certificate expires.",
    )

    is_valid: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        comment="Whether the certificate is valid.",
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
        comment="SSL validation error message.",
    )

    # ============================================================
    # Relationships
    # ============================================================

    website: Mapped["Website"] = relationship(
        back_populates="ssl_checks",
    )

    def __repr__(self) -> str:
        return (
            f"SSLCheck("
            f"id={self.id!r}, "
            f"website_id={self.website_id!r}, "
            f"is_valid={self.is_valid!r})"
        )