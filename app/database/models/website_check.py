from __future__ import annotations

"""
WebsitePulseAI Website Check Model

Stores the result of each HTTP/HTTPS monitoring check.

Author: Ayush
Project: WebsitePulseAI
"""

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, Integer, String, Text, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.database.models.website import Website


class WebsiteCheck(Base):
    """
    Website monitoring history.

    Each record represents a single monitoring execution.
    """

    __tablename__ = "website_checks"

    # ============================================================
    # Primary Key
    # ============================================================

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        comment="Unique UUID of the website check.",
    )

    # ============================================================
    # Relationship
    # ============================================================

    website_id: Mapped[str] = mapped_column(
        ForeignKey("websites.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Website associated with this monitoring record.",
    )

    # ============================================================
    # Monitoring Result
    # ============================================================

    checked_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        comment="Time when the website was checked.",
    )

    status_code: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
        comment="HTTP response status code.",
    )

    response_time_ms: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
        comment="Response time in milliseconds.",
    )

    is_up: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        comment="Whether the website was reachable.",
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
        comment="Error details if the check failed.",
    )

    # ============================================================
    # Relationships
    # ============================================================

    website: Mapped["Website"] = relationship(
        back_populates="website_checks",
    )

    def __repr__(self) -> str:
        return (
            f"WebsiteCheck("
            f"id={self.id!r}, "
            f"website_id={self.website_id!r}, "
            f"is_up={self.is_up!r})"
        )