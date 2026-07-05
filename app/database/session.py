from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker
)

from app.database.database import engine

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_ = AsyncSession,
    autoflush = False,
    expire_on_commit = False,
)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    FastAPI dependency that provides an async database session.
    The session is automatically closed after the request.
    """

    async with AsyncSessionLocal() as session:
        yield session
