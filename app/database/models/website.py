from __future__ import annotations

"""
WebsitePulseAI Website Model

Represents a website monitored by the platform.

Author: Ayush
Project: WebsitePulseAI
"""

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.database.models.ssl_check import SSLCheck
    from app.database.models.dns_check import DNSCheck
    from app.database.models.website_check import WebsiteCheck
    from app.database.models.user import User
    from app.database.models.alert import Alert


class Website(Base):
    """
    Website ORM model.

    Purpose:
        Represents a website monitored by a user.

    How it works:
        Each website belongs to exactly one user and stores
        configuration used by the monitoring engine.

    Why it's needed:
        This is the core entity of WebsitePulseAI. All monitoring,
        SSL checks, DNS checks, alerts, and reports are associated
        with a website.
    """

    __tablename__ = "websites"

    # ============================================================
    # Primary Key
    # ============================================================

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        comment="Unique UUID of the website.",
    )

    # ============================================================
    # Ownership
    # ============================================================

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Owner of this website.",
    )

    # ============================================================
    # Website Information
    # ============================================================

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Friendly website name.",
    )

    url: Mapped[str] = mapped_column(
        String(512),
        nullable=False,
        index=True,
        comment="Website URL to monitor.",
    )


    # ============================================================
    # Monitoring Configuration
    # ============================================================

    monitor_interval: Mapped[int] = mapped_column(
        Integer,
        default=60,
        nullable=False,
        comment="Monitoring interval in seconds.",
    )

    timeout: Mapped[int] = mapped_column(
        Integer,
        default=30,
        nullable=False,
        comment="HTTP request timeout in seconds.",
    )

    expected_status_code: Mapped[int] = mapped_column(
        Integer,
        default=200,
        nullable=False,
        comment="Expected HTTP status code.",
    )

    verify_ssl: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether SSL certificates should be verified.",
    )

    follow_redirects: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether HTTP redirects should be followed.",
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether monitoring is enabled.",
    )

    # ============================================================
    # Relationships
    # ============================================================

    user: Mapped["User"] = relationship(
        back_populates="websites",
    )

    website_checks: Mapped[list["WebsiteCheck"]] = relationship(
        back_populates="website",
        cascade="all, delete-orphan",
    )

    ssl_checks: Mapped[list["SSLCheck"]] = relationship(
        back_populates="website",
        cascade="all, delete-orphan",
    )

    dns_checks: Mapped[list["DNSCheck"]] = relationship(
        back_populates="website",
        cascade="all, delete-orphan",
    )


    alerts: Mapped[list["Alert"]] = relationship(
        back_populates="website",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return (
            f"Website("
            f"id={self.id!r}, "
            f"name={self.name!r}, "
            f"url={self.url!r})"
        )