"""
User schemas.
"""

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.schemas.common import UUIDSchema

class UserCreate(BaseModel):
    """
    Data required to create a user.
    """

    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class UserResponse(UUIDSchema):
    """
    User data returned by the API.
    """

    full_name: str
    email: EmailStr
    is_active: bool
    is_superuser: bool

    model_config = ConfigDict(from_attributes=True)
