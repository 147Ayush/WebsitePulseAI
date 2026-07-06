from __future__ import annotations

"""
WebsitePulseAI Alert Channel Model

Stores notification channels configured by users.

Author: Ayush
Project: WebsitePulseAI
"""

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.database.models.alert import Alert
    from app.database.models.user import User


class AlertChannel(Base):
    """
    Alert channel ORM model.

    Purpose:
        Represents a notification channel configured by a user.

    How it works:
        Each alert channel belongs to one user and can be used by
        one or more alert records to deliver notifications.

    Why it's needed:
        Separates notification configuration from monitoring logic,
        allowing users to reuse the same channel for multiple alerts.
    """

    __tablename__ = "alert_channels"

    # ============================================================
    # Primary Key
    # ============================================================

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        comment="Unique UUID of the alert channel.",
    )

    # ============================================================
    # Owner
    # ============================================================

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Owner of this notification channel.",
    )

    # ============================================================
    # Channel Configuration
    # ============================================================

    channel_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        comment="Channel type (email, slack, webhook, discord, etc.).",
    )

    destination: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Destination address (email, webhook URL, etc.).",
    )

    is_enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether this notification channel is enabled.",
    )

    # ============================================================
    # Relationships
    # ============================================================

    user: Mapped["User"] = relationship(
        back_populates="alert_channels",
    )

    alerts: Mapped[list["Alert"]] = relationship(
        back_populates="alert_channel",
        cascade="all, delete-orphan",
    )

    # ============================================================
    # Representation
    # ============================================================

    def __repr__(self) -> str:
        """
        Return a readable representation of the alert channel.

        Purpose:
            Makes debugging and logging easier by displaying
            key channel information.
        """

        return (
            f"AlertChannel("
            f"id={self.id!r}, "
            f"channel_type={self.channel_type!r}, "
            f"is_enabled={self.is_enabled!r})"
        )