import pytest

from agentsec_api.main import create_app


class _DisposableEngine:
    def __init__(self) -> None:
        self.disposed = False

    async def dispose(self) -> None:
        self.disposed = True


@pytest.mark.asyncio
async def test_app_lifespan_disposes_engine(monkeypatch: pytest.MonkeyPatch) -> None:
    engine = _DisposableEngine()
    monkeypatch.setattr("agentsec_api.main.create_engine", lambda settings: engine)
    app = create_app()

    async with app.router.lifespan_context(app):
        assert app.state.engine is engine
        assert engine.disposed is False

    assert engine.disposed is True
