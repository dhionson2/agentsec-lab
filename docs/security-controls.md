# Security Controls

## Control catalog

### SC-001 — Untrusted model output

All model outputs, including tool calls and arguments, are treated as untrusted input.

### SC-002 — Deterministic policy evaluation

Authorization decisions are made by application policy, not by the model.

### SC-003 — Least privilege

Users, agents, and tools receive only the permissions required for their purpose.

### SC-004 — Strict tool schemas

Tool inputs use typed schemas with validation, bounded fields, and explicit unknown-field behavior.

### SC-005 — Human approval

High-risk actions require explicit approval bound to the exact call and arguments.

### SC-006 — Tenant isolation

Every tenant-scoped operation validates tenant context and resource ownership.

### SC-007 — Sensitive-data redaction

Sensitive values are redacted before logs, traces, audit persistence, or error reporting.

### SC-008 — Complete audit trail

Every attempted sensitive tool execution records identity, tool, redacted arguments, decision, reason, timing, and outcome.

### SC-009 — Fail closed

Policy or authorization uncertainty results in denial.

### SC-010 — Replay resistance

Approvals and sensitive commands are single-use or idempotent where required.

### SC-011 — Safe configuration

Secrets are supplied through environment or secret-management adapters and never committed.

### SC-012 — Negative-path testing

Security controls require tests for denied and malformed scenarios, not only successful behavior.

## Control evidence

Each implemented control must link to:

- source files;
- tests;
- related specification;
- relevant threat-model entries;
- known limitations.

Do not mark a control implemented until evidence exists.
