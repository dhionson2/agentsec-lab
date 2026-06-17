# Development Guide

## Current repository state

The initial repository is documentation-first. The executable bootstrap is defined in `specs/changes/2026-06-16-project-bootstrap.md`.

## Working method

1. Select or create a specification.
2. Investigate the repository and existing patterns.
3. Update the implementation plan.
4. Implement a small, reviewable change.
5. Add tests, including negative paths.
6. Run the validation harness.
7. Record decisions and evidence.
8. Review the Git diff before committing.

## Expected local tools

The bootstrap should document exact versions and installation commands for:

- Python 3.12+;
- Docker and Docker Compose;
- the selected Python package manager;
- pre-commit.

## Environment variables

Use `.env.example` only for safe placeholders. Never commit a real `.env` file.

## Branch and commit guidance

Commits should be small, reviewable, and aligned with the active specification.

Suggested conventional commit for the documentation foundation:

```text
chore: add project foundation and security specifications
```

## Bootstrap development workflow

After creating a Python 3.12 virtual environment, install the project in editable mode with development dependencies:

```bash
python -m pip install -e '.[dev]'
```

Run the baseline validation harness before opening a review:

```bash
ruff check .
ruff format --check .
mypy .
pytest
docker compose config
```

Use `docker compose up -d postgres` for the local PostgreSQL dependency required by the readiness endpoint and future Alembic migrations.
