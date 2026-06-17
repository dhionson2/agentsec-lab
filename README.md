# AgentSec Lab

AgentSec Lab is an open-source laboratory for building and demonstrating secure AI-agent tool execution.

The project focuses on a practical question:

> How can an AI agent execute useful actions without turning model output into unchecked authority?

## Current status

**Runnable backend bootstrap.**

This repository now contains a minimal Python monorepo foundation with:

- a framework-independent `agentsec` package;
- a FastAPI API application under `apps/api`;
- typed health and readiness endpoints;
- SQLAlchemy async engine setup and Alembic scaffolding;
- PostgreSQL Docker Compose configuration;
- deterministic unit/API tests for bootstrap behavior;
- Ruff, mypy, pytest, package build, and Docker Compose validation wired into GitHub Actions.

The agent runtime is **not implemented yet**. This bootstrap intentionally does not include LLM providers, LangGraph flows, policy engine behavior, human approval, RAG, MCP, tool execution, audit tables, or a dashboard.

The active implementation record is:

```text
specs/changes/2026-06-16-project-bootstrap.md
```

## Planned capabilities

Future increments are expected to add:

- deterministic authorization policies;
- risk classification;
- strict tool-argument validation;
- human approval for sensitive actions;
- sensitive-data redaction;
- complete audit trails;
- reproducible attack scenarios;
- vulnerable-versus-protected demonstrations.

## Repository layout

```text
.
├── README.md
├── LICENSE
├── SECURITY.md
├── CONTRIBUTING.md
├── pyproject.toml
├── docker-compose.yml
├── alembic.ini
├── alembic/
├── apps/
│   └── api/
├── packages/
│   └── agentsec/
├── tests/
├── docs/
└── specs/
```

## Requirements

- Python 3.12 or newer
- Docker with Docker Compose
- `pip` and `venv`

## Setup

Run all commands from the repository root.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e '.[dev]'
cp .env.example .env
```

The `.env.example` file contains only local synthetic placeholders. Do not commit a real `.env` file.

## Start PostgreSQL

```bash
docker compose up -d postgres
docker compose ps
```

## Run the API

```bash
uvicorn agentsec_api.main:app --host 127.0.0.1 --port 8000
```

## Operational endpoints

```bash
curl -i http://127.0.0.1:8000/api/v1/health
curl -i http://127.0.0.1:8000/api/v1/readiness
```

- `/api/v1/health` reports process liveness.
- `/api/v1/readiness` verifies database reachability and returns `503` when dependencies are unavailable without exposing database connection details.
- Every response includes an `X-Correlation-ID` header. Supplying the header on a request preserves the caller-provided value.

## Validation

The local validation harness is:

```bash
python -m pip install -e '.[dev]'
ruff check .
ruff format --check .
mypy .
pytest
docker compose config
```

GitHub Actions runs the same core validation on Python 3.12 and also builds the Python package.

## Engineering approach

Complex and security-sensitive changes are planned under `specs/changes/`, implemented in small increments, validated with automated checks, and reviewed before merge.

## Roadmap

See [`docs/roadmap.md`](docs/roadmap.md).

## Security

See [`SECURITY.md`](SECURITY.md), [`docs/threat-model.md`](docs/threat-model.md), and [`docs/security-controls.md`](docs/security-controls.md).

## License

MIT. See [`LICENSE`](LICENSE).
