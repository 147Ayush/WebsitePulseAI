from __future__ import annotations

"""
WebsitePulseAI Audit Log Model

Stores important user and system events.

Author: Ayush
Project: WebsitePulseAI
"""

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.database.models.user import User


class AuditLog(Base):
    """
    Audit trail for user and system actions.
    """

    __tablename__ = "audit_logs"

    # ============================================================
    # Primary Key
    # ============================================================

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        comment="Unique UUID of the audit log entry.",
    )

    # ============================================================
    # User
    # ============================================================

    user_id: Mapped[str | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
        comment="User responsible for the action.",
    )

    # ============================================================
    # Event Information
    # ============================================================

    action: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Action performed.",
    )

    resource: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Affected resource.",
    )

    resource_id: Mapped[str | None] = mapped_column(
        String(36),
        nullable=True,
        comment="Identifier of the affected resource.",
    )

    ip_address: Mapped[str | None] = mapped_column(
        String(45),
        nullable=True,
        comment="Client IP address.",
    )

    user_agent: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
        comment="Client user agent.",
    )

    occurred_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        comment="Time when the event occurred.",
    )

    # ============================================================
    # Relationships
    # ============================================================

    user: Mapped[User | None] = relationship(
        back_populates="audit_logs",
    )

    def __repr__(self) -> str:
        return (
            f"AuditLog("
            f"id={self.id!r}, "
            f"action={self.action!r}, "
            f"resource={self.resource!r})"
        )