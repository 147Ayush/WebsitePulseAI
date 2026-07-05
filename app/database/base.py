"""
WebsitePulseAI SQLAlchemy Base

This module defines the declarative base class used by all ORM models.

Purpose:
    - Provides a shared metadata object with naming conventions.
    - Automatically generates table names.
    - Adds common timestamp columns to every model.

Author: Ayush
Project: WebsitePulseAI
"""

from datetime import datetime
import re

from sqlalchemy import DateTime, MetaData, func
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column


# ============================================================
# Naming Convention
# ============================================================
# Ensures Alembic generates consistent names for indexes,
# constraints, foreign keys, and primary keys.
# This helps keep migrations predictable and avoids database-
# generated names that vary between environments.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


# Shared metadata object used by every ORM model.
convention_metadata = MetaData(
    naming_convention=NAMING_CONVENTION
)


class Base(DeclarativeBase):
    """
    Base declarative class for all SQLAlchemy ORM models.

    Purpose:
        Provides a common metadata object, automatic table naming,
        and shared timestamp columns.

    How it works:
        Every database model inherits from this class, allowing
        SQLAlchemy and Alembic to treat all models consistently.

    Why it's needed:
        Eliminates duplicate code and enforces a consistent
        database structure across the application.
    """

    metadata = convention_metadata

    @declared_attr.directive
    def __tablename__(cls) -> str:
        """
        Automatically generate a table name from the class name.

        Example:
            User -> user
            Website -> website
            WebsiteCheck -> website_check

        Note:
            Individual models may override __tablename__ if a
            different table name is desired (for example, "users").
        """

        return re.sub(r"(?<!^)(?=[A-Z])", "_", cls.__name__).lower()

    # ============================================================
    # Common Timestamp Columns
    # ============================================================

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment="Timestamp when the record was created.",
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
        comment="Timestamp when the record was last updated.",
    )