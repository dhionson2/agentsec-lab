# Roadmap

## Phase 0 — Documentation and repository standards

- engineering workflow;
- execution-plan standard;
- architecture and threat-model foundation;
- security-control catalog;
- bootstrap specification.

## Phase 1 — Executable foundation

- Python workspace;
- FastAPI health and readiness;
- framework-independent core package;
- PostgreSQL, SQLAlchemy, and Alembic foundation;
- Ruff, mypy, pytest, pre-commit;
- Docker Compose;
- structured logging and correlation IDs.

## Phase 2 — Security policy engine

- execution context;
- tool metadata;
- risk levels;
- `ALLOW`, `DENY`, `REQUIRE_APPROVAL`, `LOG_ONLY`;
- deterministic policy evaluation;
- framework-independent unit tests.

## Phase 3 — Secure tool execution

- typed tool registry;
- policy interception;
- argument validation;
- audit attempts and outcomes;
- redaction;
- synthetic help-desk tools.

## Phase 4 — Human approval

- approval persistence;
- exact-call binding;
- expiration and single-use enforcement;
- approve/reject APIs;
- resume execution safely.

## Phase 5 — Agent runtime

- LangGraph adapter;
- local-model option;
- optional external provider adapters;
- vulnerable and protected execution modes.

## Phase 6 — Security scenarios

- direct prompt injection;
- indirect prompt injection;
- unauthorized tool call;
- excessive agency;
- tenant leakage;
- sensitive-data exposure;
- approval replay.

## Phase 7 — Dashboard

- pending approvals;
- execution history;
- blocked actions;
- policy reasons;
- attack-scenario demonstrations.

## Phase 8 — Open-source hardening

- CI;
- dependency scanning;
- release process;
- package publishing evaluation;
- contribution templates;
- public documentation and demo video.
