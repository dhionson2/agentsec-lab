"""Pydantic response models for operational endpoints."""

from pydantic import BaseModel, ConfigDict

from agentsec import HealthStatus


class HealthResponse(BaseModel):
    """Response returned by the health endpoint."""

    model_config = ConfigDict(extra="forbid")

    status: HealthStatus
    service: str
    environment: str


class ReadinessResponse(HealthResponse):
    """Response returned by the readiness endpoint."""

    database: HealthStatus
