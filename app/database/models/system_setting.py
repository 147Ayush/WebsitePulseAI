from __future__ import annotations

"""
WebsitePulseAI System Setting Model

Stores global application configuration.

Author: Ayush
Project: WebsitePulseAI
"""

import uuid

from sqlalchemy import Boolean, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class SystemSetting(Base):
    """
    Global application settings.
    """

    __tablename__ = "system_settings"

    # ============================================================
    # Primary Key
    # ============================================================

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        comment="Unique UUID of the system setting.",
    )

    # ============================================================
    # Setting
    # ============================================================

    key: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
        comment="Unique setting key.",
    )

    value: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Setting value.",
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
        comment="Description of the setting.",
    )

    is_editable: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether administrators can edit this setting.",
    )

    def __repr__(self) -> str:
        return (
            f"SystemSetting("
            f"id={self.id!r}, "
            f"key={self.key!r})"
        )