from agentsec import HealthStatus


def test_agentsec_core_imports_without_web_framework() -> None:
    assert HealthStatus.OK.value == "ok"
