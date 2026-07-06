"""
User repository.

Contains database operations for User objects.

Author: Ayush
Project: WebsitePulseAI
"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.user import User
from app.repositories.base import BaseRepository

class UserRepository(BaseRepository):
    """
    Repository responsible for User database operations.
    """

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(db)

    async def get_by_id(self, user_id: str) -> User | None:
        """
        Retrieve a user by UUID.
        """

        result = await self.db.execute(
            select(User).where(User.id == user_id)
        )

        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> User | None:
        """
        Retrieve a user by email address.
        """

        result = await self.db.execute(
            select(User).where(User.email == email)
        )

        return result.scalar_one_or_none()

    async def create(self, user: User) -> User:
        """
        Persist a new user.
        """

        self.db.add(user)

        await self.db.commit()

        await self.db.refresh(user)

        return user