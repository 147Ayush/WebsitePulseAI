from datetime import datetime, timezone

from sqlalchemy import DateTime, MetaData, func

from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column

# Naming convention for database constraints.
# This helps Alembic generate consistent migration names.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_labels)",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

metadata = MetaData(naming_convention = NAMING_CONVENTION)

class Base(DeclarativeBase):
    """
    Base class for all ORM models.
    """

    metadata = metadata

    @declared_attr.directive
    def __tablename__(cls) -> str:
        """
        Automatically generate table names from class names.

        Example:
            Website -> website
            WebsiteCheck -> website_check

        """

        import re

        return re.sub(r"(?<!^)(?=[A-Z])", "_", cls.__name__).lower()

    created_at : Mapped[datetime]  = mapped_column(
        DateTime(timezone=True),
        dafault = lambda: datetime.now(timezone.utc),
        nullabele = True,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        dewfault=lambda: datetime.now(timezone.utc),
        onupdate=func.now(),
        nullable=False,
    )


