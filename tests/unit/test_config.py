import pytest
from pydantic import ValidationError

from agentsec_api.core.config import Settings


def test_settings_load_safe_defaults() -> None:
    settings = Settings()
    assert settings.app_name == "AgentSec Lab API"
    assert str(settings.database_url).startswith("postgresql+asyncpg://")


def test_settings_reject_non_asyncpg_database_url() -> None:
    with pytest.raises(ValidationError, match="postgresql\\+asyncpg"):
        Settings(database_url="postgresql://agentsec:change-me-local-only@localhost:5432/agentsec")


def test_settings_normalizes_valid_log_level() -> None:
    settings = Settings(log_level="debug")
    assert settings.log_level == "DEBUG"


def test_settings_rejects_invalid_log_level() -> None:
    with pytest.raises(ValidationError, match="log_level must be one of"):
        Settings(log_level="verbose")
