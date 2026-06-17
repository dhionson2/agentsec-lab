"""Database engine and session helpers."""

from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from agentsec_api.core.config import Settings, get_settings


def create_engine(settings: Settings | None = None) -> AsyncEngine:
    """Create a SQLAlchemy 2 async engine from settings."""

    active_settings = settings or get_settings()
    return create_async_engine(
        str(active_settings.database_url),
        echo=active_settings.database_echo,
        pool_pre_ping=True,
    )


async def get_session(engine: AsyncEngine) -> AsyncIterator[AsyncSession]:
    """Yield an async SQLAlchemy session bound to the provided engine."""

    session_maker = async_sessionmaker(engine, expire_on_commit=False)
    async with session_maker() as session:
        yield session
