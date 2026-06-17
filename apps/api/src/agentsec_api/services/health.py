"""Operational health services."""

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncEngine

from agentsec import HealthStatus
from agentsec_api.core.config import Settings
from agentsec_api.schemas.health import HealthResponse, ReadinessResponse


def get_health(settings: Settings) -> HealthResponse:
    """Return static process health without checking dependencies."""

    return HealthResponse(
        status=HealthStatus.OK,
        service=settings.app_name,
        environment=settings.environment,
    )


async def get_readiness(settings: Settings, engine: AsyncEngine) -> ReadinessResponse:
    """Check database reachability without exposing connection details."""

    database_status = HealthStatus.OK
    overall_status = HealthStatus.OK
    try:
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))
    except (OSError, RuntimeError, SQLAlchemyError):
        database_status = HealthStatus.NOT_READY
        overall_status = HealthStatus.NOT_READY
    return ReadinessResponse(
        status=overall_status,
        service=settings.app_name,
        environment=settings.environment,
        database=database_status,
    )
