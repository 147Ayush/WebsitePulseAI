from __future__ import annotations

"""
WebsitePulseAI DNS Check Model

Stores DNS monitoring results.

Author: Ayush
Project: WebsitePulseAI
"""

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.database.models.website import Website


class DNSCheck(Base):
    """
    DNS monitoring history.
    """

    __tablename__ = "dns_checks"

    # ============================================================
    # Primary Key
    # ============================================================

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        comment="Unique UUID of the DNS check.",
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
    # DNS Result
    # ============================================================

    checked_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        comment="Time when the DNS lookup was performed.",
    )

    record_type: Mapped[str] = mapped_column(
        String(10),
        default="A",
        nullable=False,
        comment="DNS record type (A, AAAA, MX, CNAME, TXT, etc.).",
    )

    resolved_value: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
        comment="Resolved DNS value or IP address.",
    )

    lookup_time_ms: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
        comment="DNS lookup duration in milliseconds.",
    )

    is_resolved: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        comment="Whether the DNS query succeeded.",
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
        comment="DNS error message if resolution failed.",
    )

    # ============================================================
    # Relationships
    # ============================================================

    website: Mapped["Website"] = relationship(
        back_populates="dns_checks",
    )

    def __repr__(self) -> str:
        return (
            f"DNSCheck("
            f"id={self.id!r}, "
            f"website_id={self.website_id!r}, "
            f"is_resolved={self.is_resolved!r})"
        )