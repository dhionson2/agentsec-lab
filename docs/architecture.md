# Architecture

## Purpose

AgentSec Lab is an open-source laboratory for demonstrating secure AI-agent tool execution. It must make security decisions visible, testable, and reproducible.

## Target architecture

```text
Client
  ↓
FastAPI application
  ↓
Agent runtime adapter
  ↓
Security execution pipeline
  ├── authentication context
  ├── authorization and tenant checks
  ├── argument validation
  ├── deterministic policy evaluation
  ├── approval decision
  ├── redaction
  └── audit event
  ↓
Tool adapter
  ↓
Synthetic help-desk domain / external adapter
```

## Modules

### `packages/agentsec`

Framework-independent security domain.

Expected responsibilities:

- policy models and decisions;
- risk levels;
- execution context;
- tool metadata;
- approval contracts;
- audit contracts;
- redaction contracts;
- domain exceptions.

It should not depend directly on FastAPI, LangGraph, React, or concrete database implementations.

### `apps/api`

FastAPI application and infrastructure adapters.

Expected responsibilities:

- HTTP API;
- authentication adapter;
- application services;
- persistence adapters;
- agent-runtime adapter;
- approval API;
- audit-query API;
- configuration and observability.

### `apps/dashboard`

Future React/TypeScript interface for:

- approvals;
- execution history;
- blocked actions;
- policy decisions;
- security demonstrations.

### `attack_scenarios`

Reproducible demonstrations of insecure and protected behavior.

### `tests`

Cross-module integration, security, and end-to-end tests.

## Initial boundaries

The first bootstrap must not implement the full agent runtime. It establishes package boundaries, API readiness, persistence infrastructure, and quality tooling.

## Dependency direction

```text
apps/api → packages/agentsec
infrastructure adapters → domain interfaces
agent framework adapter → packages/agentsec
packages/agentsec → Python standard library and narrowly justified core dependencies
```

Dependencies must not point from `packages/agentsec` to application frameworks.

## Architectural priorities

1. Security decisions are deterministic.
2. Model output is never trusted implicitly.
3. Tools are narrow and typed.
4. Approvals bind to exact calls.
5. Sensitive data is redacted before observability or persistence.
6. Every attempted sensitive action is auditable.
7. The project remains runnable locally.

## Executable bootstrap boundaries

The initial executable foundation keeps the domain package and web application separated:

- `packages/agentsec` contains framework-independent domain values shared by the application boundary.
- `apps/api` contains FastAPI routes, Pydantic response models, application settings, logging, correlation-ID middleware, and SQLAlchemy infrastructure.
- PostgreSQL is the runtime database target through SQLAlchemy 2 and Alembic; no domain tables are introduced in the bootstrap.

Route handlers remain thin and delegate operational behavior to service functions so future domain rules do not accumulate inside FastAPI endpoints.
