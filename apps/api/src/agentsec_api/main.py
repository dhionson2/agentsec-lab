"""FastAPI application factory."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from agentsec_api.api.v1.health import router as health_router
from agentsec_api.core.config import Settings, get_settings
from agentsec_api.core.correlation import correlation_id_middleware
from agentsec_api.core.logging import configure_logging
from agentsec_api.db.session import create_engine


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and configure the FastAPI application."""

    active_settings = settings or get_settings()
    configure_logging(active_settings.log_level)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.engine = create_engine(active_settings)
        try:
            yield
        finally:
            await app.state.engine.dispose()

    app = FastAPI(title=active_settings.app_name, version="0.1.0", lifespan=lifespan)
    app.middleware("http")(correlation_id_middleware)
    app.include_router(health_router, prefix="/api/v1")
    return app


app = create_app()
