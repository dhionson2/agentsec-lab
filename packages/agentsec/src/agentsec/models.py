"""Small framework-independent domain models for the bootstrap."""

from enum import StrEnum


class HealthStatus(StrEnum):
    """Stable health status values shared at application boundaries."""

    OK = "ok"
    NOT_READY = "not_ready"
