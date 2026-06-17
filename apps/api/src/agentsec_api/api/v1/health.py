"""Versioned operational endpoints."""

from typing import cast

from fastapi import APIRouter, Depends, Request, Response, status
from sqlalchemy.ext.asyncio import AsyncEngine

from agentsec import HealthStatus
from agentsec_api.core.config import Settings, get_settings
from agentsec_api.schemas.health import HealthResponse, ReadinessResponse
from agentsec_api.services.health import get_health, get_readiness

router = APIRouter(tags=["operations"])


def get_engine(request: Request) -> AsyncEngine:
    """Return the application-scoped SQLAlchemy engine."""

    return cast(AsyncEngine, request.app.state.engine)


@router.get("/health", response_model=HealthResponse)
def health(settings: Settings = Depends(get_settings)) -> HealthResponse:
    """Return process liveness."""

    return get_health(settings)


@router.get("/readiness", response_model=ReadinessResponse)
async def readiness(
    response: Response,
    settings: Settings = Depends(get_settings),
    database_engine: AsyncEngine = Depends(get_engine),
) -> ReadinessResponse:
    """Return dependency readiness."""

    readiness_response = await get_readiness(settings, database_engine)
    if readiness_response.status is HealthStatus.NOT_READY:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return readiness_response
