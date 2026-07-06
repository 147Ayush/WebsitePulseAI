from __future__ import annotations

"""
WebsitePulseAI API Key Model

Stores API keys used to authenticate requests to the WebsitePulseAI API.

Author: Ayush
Project: WebsitePulseAI
"""

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.database.models.user import User


class APIKey(Base):
    """
    API key belonging to a user.
    """

    __tablename__ = "api_keys"

    # ============================================================
    # Primary Key
    # ============================================================

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        comment="Unique UUID of the API key.",
    )

    # ============================================================
    # Owner
    # ============================================================

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Owner of this API key.",
    )

    # ============================================================
    # API Key Information
    # ============================================================

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Friendly name for the API key.",
    )

    key_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
        comment="Hashed API key.",
    )

    last_used_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        comment="Last time this API key was used.",
    )

    expires_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        comment="Expiration date of the API key.",
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether this API key is active.",
    )

    # ============================================================
    # Relationships
    # ============================================================

    user: Mapped["User"] = relationship(
        back_populates="api_keys",
    )

    def __repr__(self) -> str:
        return (
            f"APIKey("
            f"id={self.id!r}, "
            f"name={self.name!r}, "
            f"is_active={self.is_active!r})"
        )