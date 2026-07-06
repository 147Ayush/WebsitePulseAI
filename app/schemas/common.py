"""
Common Pydantic schemas used across the application.
"""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

class ORMBaseSchema(BaseModel):
    """
    Base schema for ORM responses.
    """

    model_config = ConfigDict(from_attributes=True)


class TimestampSchema(ORMBaseSchema):
    """
    Shared timestamp fields.
    """

    created_at: datetime
    updated_at: datetime


class UUIDSchema(TimestampSchema):
    """
    Base schema containing an ID and timestamps.
    """
    id: UUID