import pytest
from httpx import ASGITransport, AsyncClient

from agentsec_api.api.v1.health import get_engine
from agentsec_api.main import create_app


class _FakeConnection:
    def __init__(self, *, should_fail: bool) -> None:
        self._should_fail = should_fail

    async def __aenter__(self) -> "_FakeConnection":
        if self._should_fail:
            raise RuntimeError("simulated database outage with internal hostname db.internal")
        return self

    async def __aexit__(self, exc_type: object, exc: object, traceback: object) -> None:
        return None

    async def execute(self, statement: object) -> None:
        if self._should_fail:
            raise RuntimeError("simulated database outage")
        return None


class _FakeEngine:
    def __init__(self, *, should_fail: bool = False) -> None:
        self._should_fail = should_fail

    def connect(self) -> _FakeConnection:
        return _FakeConnection(should_fail=self._should_fail)


@pytest.mark.asyncio
async def test_health_endpoint_returns_correlation_id() -> None:
    app = create_app()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/api/v1/health", headers={"X-Correlation-ID": "test-cid"})

    assert response.status_code == 200
    assert response.headers["X-Correlation-ID"] == "test-cid"
    assert response.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_readiness_endpoint_reports_available_database() -> None:
    app = create_app()
    app.dependency_overrides[get_engine] = lambda: _FakeEngine()

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/api/v1/readiness")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["database"] == "ok"


@pytest.mark.asyncio
async def test_readiness_endpoint_reports_unavailable_database_without_details() -> None:
    app = create_app()
    app.dependency_overrides[get_engine] = lambda: _FakeEngine(should_fail=True)

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/api/v1/readiness")

    assert response.status_code == 503
    body = response.json()
    assert body["status"] == "not_ready"
    assert body["database"] == "not_ready"

    forbidden_fragments = [
        "postgresql",
        "asyncpg",
        "agentsec",
        "change-me-local-only",
        "localhost",
        "db.internal",
        "traceback",
        "RuntimeError",
        "simulated database outage",
    ]
    for fragment in forbidden_fragments:
        assert fragment not in response.text
