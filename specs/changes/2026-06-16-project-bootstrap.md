# Bootstrap the AgentSec Lab repository

## Status

- State: Partially completed
- Created: 2026-06-16
- Updated: 2026-06-16
- Owner: Project maintainer
- Human review: Pending

## Mission

Create the first executable version of AgentSec Lab from the documentation-only foundation.

The result must provide a clean Python monorepo foundation, a working FastAPI health endpoint, a framework-independent security core package, PostgreSQL infrastructure, quality tooling, and passing baseline validation.

## Why this matters

The repository must establish safe boundaries and engineering standards before agent behavior is implemented. The bootstrap should make later security controls testable without prematurely adding a full agent runtime or dashboard.

## Scope

- configure Python 3.12+ project metadata;
- create `apps/api` FastAPI application;
- create `packages/agentsec` framework-independent Python package;
- configure PostgreSQL with Docker Compose;
- configure SQLAlchemy and Alembic foundation;
- configure Pydantic settings and `.env.example` usage;
- configure Ruff, mypy, pytest, pytest-asyncio, and pre-commit;
- create `/api/v1/health` and `/api/v1/readiness` endpoints;
- create structured logging and correlation-ID foundation;
- add unit and API smoke tests;
- update README with exact local setup commands;
- preserve all security and workflow documents.

## Out of scope

- real LLM provider integration;
- LangGraph agent implementation;
- tool calling;
- policy engine behavior;
- approval workflow;
- audit database tables;
- dashboard implementation;
- RAG;
- MCP;
- Kubernetes;
- production cloud deployment.

## Current-state investigation

The repository now contains a runnable backend bootstrap moved from the temporary `public-repo/` subtree to the real repository root. Agent features remain intentionally unimplemented.

Before implementation, inspect every committed file and confirm the intended package layout.

## Security analysis

### Assets

- local configuration;
- database credentials;
- future agent and audit data;
- API availability and diagnostic output.

### Trust boundaries

- local client to FastAPI;
- FastAPI to PostgreSQL;
- environment variables to application configuration.

### Required controls

- no hard-coded secrets;
- safe `.env.example` placeholders;
- no stack traces in normal API responses;
- correlation IDs without sensitive content;
- readiness must not expose credentials or database details;
- database user and password configurable by environment;
- framework-independent core package.

## Skills used

- [ ] investigate-project
- [ ] python-backend
- [ ] agent-security
- [ ] threat-model
- [ ] validation
- [ ] api-contracts

## Implementation plan

Detailed implementation plan recorded before code changes on 2026-06-16:

- [x] 1. Inspect the committed foundation and record findings
- [x] 2. Choose and document the Python workspace/package layout
- [x] 3. Configure `pyproject.toml` and quality tools
- [x] 4. Create the framework-independent `agentsec` package
- [x] 5. Create the FastAPI application and configuration
- [x] 6. Add PostgreSQL, SQLAlchemy, and Alembic foundation
- [x] 7. Add health, readiness, structured logging, and correlation IDs
- [x] 8. Add unit and API smoke tests
- [x] 9. Add Docker Compose and exact local-development commands
- [x] 10. Run the complete validation harness
- [x] 11. Update this specification with evidence
- [x] 12. Present the final report and commit the correction round

## Acceptance criteria

- Python version and dependencies are explicitly pinned or constrained.
- `apps/api` starts locally using a documented command.
- `/api/v1/health` returns a stable typed response.
- `/api/v1/readiness` reports dependency readiness without leaking details.
- PostgreSQL can start using Docker Compose.
- Alembic configuration exists and can connect through environment configuration.
- `packages/agentsec` imports without FastAPI or LangGraph dependencies.
- Ruff, formatting check, mypy, and pytest pass.
- README contains copy-pasteable setup and validation commands.
- No real provider integration or security-feature implementation is added.
- No secrets are committed.
- Correction-round changes are committed on the current branch as requested.

## Validation plan

The implementation must validate the configured commands and run at least:

```bash
ruff check .
ruff format --check .
mypy .
pytest

docker compose config
docker compose up -d
docker compose ps
```

Also run a local API smoke check and document the exact command and response.

## Decisions and trade-offs

Initial plan before implementation:

- Use a `src` layout inside `packages/agentsec` and `apps/api` with editable installs from a root `pyproject.toml` so import paths stay explicit and packages remain separated.
- Keep `packages/agentsec` limited to Python standard library plus Pydantic boundary/domain models; it must not import FastAPI, SQLAlchemy, LangGraph, or provider SDKs.
- Use FastAPI only in `apps/api`, with route handlers delegating health/readiness behavior to small service functions.
- Use SQLAlchemy 2 async engine and Alembic with environment-driven database URLs. PostgreSQL is the documented runtime database; SQLite with `aiosqlite` is included only for fast local tests of readiness behavior without requiring Docker.
- Use `structlog` for structured JSON logging and a small ASGI middleware for correlation IDs.
- Keep Docker Compose limited to PostgreSQL and the API service for the bootstrap; no dashboard, LLM, LangGraph, or Kubernetes resources are added.

Investigation evidence:

- Read the active specification, README, CONTRIBUTING, SECURITY, and all current files under `docs/`.
- Inspected repository structure with `find public-repo -maxdepth 4 -type f`.
- Checked git state with `git status --short`; before implementation only existing documentation/placeholders were present and no tracked source application existed.


## Correction round: 2026-06-16

### Corrections performed

- Moved the bootstrap contents from `public-repo/` to the repository root and removed the empty `public-repo/` directory.
- Added `.github/workflows/ci.yml` for Python 3.12 CI validation.
- Reworked readiness tests to use controlled dependency overrides and fake database engines instead of depending on Docker or a real PostgreSQL outage.
- Added deterministic coverage for database-ready and database-not-ready readiness responses.
- Added response-leak checks covering URL schemes, driver names, placeholder user/password fragments, host fragments, stack-trace terms, exception type names, and simulated internal error details.
- Replaced permissive `PostgresDsn | str` configuration with a validated `PostgresDsn` that requires the SQLAlchemy asyncpg scheme `postgresql+asyncpg`.
- Removed unused premature CORS configuration.
- Added explicit log-level normalization and validation for `DEBUG`, `INFO`, `WARNING`, `ERROR`, and `CRITICAL`.
- Reworked FastAPI lifecycle management so the SQLAlchemy async engine is created during application lifespan and disposed with `await engine.dispose()` on shutdown.
- Kept engine lookup injectable via FastAPI dependency overrides for tests.
- Updated README wording to describe the real runnable backend bootstrap and clearly state that agent/LLM/LangGraph/policy/RAG/MCP/dashboard functionality is not implemented.

### Files moved

- All tracked bootstrap files and directories formerly under `public-repo/` were moved to the repository root, including `README.md`, `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, `pyproject.toml`, `docker-compose.yml`, `alembic.ini`, `alembic/`, `apps/`, `packages/`, `tests/`, `docs/`, `specs/`, and `attack_scenarios/`.

### Technical decisions

- Readiness tests use FastAPI dependency overrides rather than a real database so unit/API tests are deterministic and do not require Docker.
- The runtime database URL remains compatible with SQLAlchemy by storing a Pydantic `PostgresDsn` and converting it with `str()` only when creating the engine.
- The API owns the engine lifecycle through FastAPI lifespan rather than creating a global engine at module import time.
- CI performs package build because the repository has a valid Hatch build configuration.

### Tests added or updated

- `tests/integration/test_health_api.py` now covers health, readiness success, readiness failure, and sensitive-detail redaction.
- `tests/unit/test_config.py` now covers default settings, asyncpg URL enforcement, log-level normalization, and invalid log-level rejection.
- `tests/unit/test_lifespan.py` verifies application shutdown disposes the injected SQLAlchemy engine.

### Validation executed in this environment

- `python -m pip install -e '.[dev]'`: blocked by network/proxy limitation while installing `hatchling` (`Tunnel connection failed: 403 Forbidden`).
- `ruff check .`: passed.
- `ruff format --check .`: passed.
- `mypy .`: blocked because dependencies could not be installed; Pydantic mypy plugin import failed with `No module named 'pydantic'`.
- `pytest`: blocked because dependencies could not be installed; collection failed for missing `httpx`, `pydantic`, and `fastapi`.
- `docker compose config`: blocked because Docker is not installed in this environment.

### Bootstrap completion status

The bootstrap remains **partially completed in this execution environment** until the mandatory dependency-backed validations (`mypy .`, `pytest`, and `docker compose config`) pass in CI or in a local environment with package-index and Docker access.

## Execution evidence

- Created a root Python project configuration in `pyproject.toml` with Python `>=3.12`, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic, PostgreSQL driver, structured logging, pytest, pytest-asyncio, Ruff, mypy, and pre-commit configuration.
- Created `packages/agentsec/src/agentsec` as the framework-independent package. It contains no FastAPI, LangGraph, database, or provider imports.
- Created `apps/api/src/agentsec_api` with environment settings, structured JSON logging, correlation-ID middleware, FastAPI factory, versioned health/readiness routes, Pydantic response models, SQLAlchemy async engine setup, and Alembic environment.
- Created Docker Compose PostgreSQL infrastructure with configurable database name, user, password, and port.
- Updated `.env.example` with safe local placeholders and no real secrets.
- Added unit and API smoke tests for package import, settings defaults, health endpoint behavior, correlation ID propagation, and readiness failure behavior without leaking connection details.
- Updated README, development guide, and architecture documentation with bootstrap setup, validation commands, and package boundaries.
- Reviewed final diff with `git diff` and scanned for accidental secrets with ripgrep patterns.

## Validation results

- `python -m pip install -e '.[dev]'`: failed because the environment could not reach the package index for `hatchling` (`Tunnel connection failed: 403 Forbidden`). This is an environment/network limitation, not an implementation error.
- `ruff check .`: passed after formatting/import fixes.
- `ruff format --check .`: passed (`16 files already formatted`).
- `mypy .`: blocked because runtime dependencies could not be installed; error was `No module named 'pydantic'` while loading the Pydantic mypy plugin.
- `pytest -q`: blocked because runtime/test dependencies could not be installed; collection failed for missing `httpx` and `pydantic`.
- `docker compose config`: blocked because `docker` is not installed in this execution environment.
- `docker compose up -d postgres`: blocked because `docker` is not installed in this execution environment.
- `docker compose ps`: blocked because `docker` is not installed in this execution environment.
- `python -m uvicorn agentsec_api.main:app --host 127.0.0.1 --port 8000`: blocked because `uvicorn` is not installed due to the dependency-install network limitation.
- `curl -i http://127.0.0.1:8000/api/v1/health`: could not connect because the API could not start without installed dependencies.
- `curl -i http://127.0.0.1:8000/api/v1/readiness`: could not connect because the API could not start without installed dependencies.
- `rg -n "(?i)(api[_-]?key|secret|token|BEGIN (RSA|OPENSSH|PRIVATE)|sk-[A-Za-z0-9])" . ...`: passed with no findings after using safe placeholders.
- `git diff`: reviewed the implementation diff before finalizing.

## Problems and deviations

- The validation environment does not have application dependencies installed and cannot fetch build/runtime dependencies from the package index due to a `403 Forbidden` tunnel error.
- Docker is not installed in the validation environment, so Docker Compose configuration and PostgreSQL startup could not be executed here.
- Because dependencies and Docker are unavailable, live API startup and curl endpoint smoke tests could not be completed in this environment. The exact documented commands are present for a normal development machine.

## Final result

Partially completed in this environment: the repository bootstrap files, configuration, tests, documentation, and specification evidence were implemented. Ruff validation passed. Dependency installation, mypy, pytest, Docker Compose, application startup, and curl smoke checks are blocked by environment limitations rather than by known implementation defects.

## Follow-up: CI mypy typing fixes on 2026-06-16

### Errors found

- `apps/api/src/agentsec_api/core/config.py`: `database_url` was annotated as `PostgresDsn`, but its default value was provided as a raw string through `Field(default=...)`, which caused mypy to reject the assignment shape expected for the annotated field.
- `apps/api/src/agentsec_api/api/v1/health.py`: `get_engine()` declared an `AsyncEngine` return type, but returned `request.app.state.engine` directly. FastAPI/Starlette application state is dynamically typed as `Any`, so mypy could not verify the concrete return type.

### Corrections applied

- Replaced the `database_url` default with a typed `PostgresDsn(...)` instance and removed the now-unused `Field` import. The existing `validate_asyncpg_database_url()` validator remains in place and continues to require the `postgresql+asyncpg` scheme.
- Imported `cast` from `typing` in the health route module and changed `get_engine()` to return `cast(AsyncEngine, request.app.state.engine)`.

### Validation executed for this follow-up

- `ruff check .`: passed with `All checks passed!`.
- `ruff format --check .`: passed with `17 files already formatted`.
- `mypy .`: blocked in this container before repository type checking because the Pydantic mypy plugin could not be imported: `No module named 'pydantic'`.
- `pytest`: blocked during collection because runtime/test dependencies are unavailable in this container: `httpx`, `pydantic`, and `fastapi` are missing.
- `python -m build`: blocked because the `build` module is not installed in this container.
- `docker compose config`: blocked because `docker` is not installed in this container.
- `python -m pip install -e '.[dev]'`: attempted to satisfy missing dependencies, but the package-index connection is blocked by the environment/proxy while resolving `hatchling` with `Tunnel connection failed: 403 Forbidden`.

### GitHub Actions result

- Reported incoming PR status: GitHub Actions failed at the `mypy` step.
- Result after this local follow-up: not rerun from this container. The `gh` CLI is unavailable here, and the local environment cannot install dependencies required to reproduce the full CI job. The code changes are limited to the two reported typing defects so that the next GitHub Actions run can validate the fix.
