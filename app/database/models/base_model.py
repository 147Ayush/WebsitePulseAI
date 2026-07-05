"""
Base ORM model for WebsitePulseAI.

This module defines common columns shared by all database models.

Author: Ayush
Project: WebsitePulseAI
"""

from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column


class TimestampMixin:
    """
    Mixin providing automatic timestamp columns.

    Purpose:
        Ensures every model records when it was created
        and when it was last updated.

    How it works:
        - created_at is populated automatically when the row is inserted.
        - updated_at is automatically refreshed whenever the row is updated.

    Why it's needed:
        These timestamps are useful for auditing, debugging,
        reporting, and displaying record history.
    """

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )