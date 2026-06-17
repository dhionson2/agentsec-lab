"""Environment-driven application configuration."""

from typing import Literal

from pydantic import PostgresDsn, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_prefix="AGENTSEC_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "AgentSec Lab API"
    environment: str = "local"
    log_level: LogLevel = "INFO"
    database_url: PostgresDsn = PostgresDsn(
        "postgresql+asyncpg://agentsec:change-me-local-only@localhost:5432/agentsec"
    )
    database_echo: bool = False

    @field_validator("database_url")
    @classmethod
    def validate_asyncpg_database_url(cls, value: PostgresDsn) -> PostgresDsn:
        """Require a PostgreSQL URL compatible with SQLAlchemy's asyncpg dialect."""

        if value.scheme != "postgresql+asyncpg":
            msg = "database_url must use the postgresql+asyncpg scheme"
            raise ValueError(msg)
        return value

    @field_validator("log_level", mode="before")
    @classmethod
    def normalize_log_level(cls, value: str) -> str:
        """Normalize accepted log levels and reject unsupported values clearly."""

        normalized = value.upper()
        valid_levels = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
        if normalized not in valid_levels:
            msg = f"log_level must be one of: {', '.join(sorted(valid_levels))}"
            raise ValueError(msg)
        return normalized


def get_settings() -> Settings:
    """Return application settings."""

    return Settings()
