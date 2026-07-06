"""
WebsitePulseAI User Model

This module defines the application's user entity.

Author: Ayush
Project: WebsitePulseAI
"""

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.database.models.website import Website
    from app.database.models.api_key import APIKey
    from app.database.models.audit_log import AuditLog
    from app.database.models.alert_channel import AlertChannel


class User(Base):
    """
    User ORM model.

    Purpose:
        Represents a user account within WebsitePulseAI.

    How it works:
        Each row corresponds to a registered user who can own
        monitored websites, configure alerts, and access the dashboard.

    Why it's needed:
        This is the foundation for authentication, authorization,
        ownership, and future multi-user support.
    """

    __tablename__ = "users"

    # ============================================================
    # Relationships
    # ============================================================

    websites: Mapped[list["Website"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    api_keys: Mapped[list["APIKey"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    audit_logs: Mapped[list["AuditLog"]] = relationship(
        back_populates="user",
        lazy="selectin",
    )

    alert_channels: Mapped[list["AlertChannel"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # ============================================================
    # Primary Key
    # ============================================================

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        comment="Unique UUID of the user.",
    )

    # ============================================================
    # User Information
    # ============================================================

    full_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="User's full name.",
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False,
        comment="Unique email address used for login.",
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="Securely hashed password.",
    )

    # ============================================================
    # Account Status
    # ============================================================

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Indicates whether the account is active.",
    )

    is_superuser: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
        comment="Indicates whether the user has administrator privileges.",
    )

    def __repr__(self) -> str:
        """
        Return a readable representation of the user.

        Purpose:
            Makes debugging and logging easier by displaying
            key user information.
        """

        return (
            f"User("
            f"id={self.id!r}, "
            f"email={self.email!r}, "
            f"is_active={self.is_active!r})"
        )