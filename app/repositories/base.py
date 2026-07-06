"""
Base repository for WebsitePulseAI.

Provides common functionality shared by all repositories.

Author: Ayush
Project: WebsitePulseAI
"""

from sqlalchemy.ext.asyncio import AsyncSession

class BaseRepository:
    """
    Base repository.

    Purpose:
        Stores the database session used by child repositories.

    Why it's needed:
        Prevents repeating the same constructor in every repository.
    """

    def __init__(self, db: AsyncSession) -> None:
        self.db = db

