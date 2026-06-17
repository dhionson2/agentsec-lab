# Threat Model

## Scope

This threat model covers the intended AgentSec Lab platform and must evolve with each new capability.

## Assets

- user and tenant identities;
- roles and permissions;
- tool definitions;
- tool arguments and results;
- approvals;
- audit events;
- model prompts and responses;
- provider credentials;
- database data;
- application configuration.

## Actors

- authenticated user;
- tenant administrator;
- human approver;
- AI agent;
- model provider;
- application operator;
- malicious or compromised user;
- attacker controlling external content;
- compromised dependency or integration.

## Trust boundaries

1. Browser or API client ↔ FastAPI.
2. FastAPI ↔ authentication provider.
3. Application ↔ model provider.
4. Agent runtime ↔ security policy engine.
5. Security policy engine ↔ tool adapter.
6. Application ↔ PostgreSQL.
7. Application ↔ observability systems.
8. External content ↔ model context.

## Initial threats

| Threat | Example | Required mitigation | Evidence target |
|---|---|---|---|
| Direct prompt injection | User asks the model to ignore policy and call a restricted tool | Deterministic authorization outside the model | Deny-path test |
| Indirect prompt injection | A document tells the agent to export data | Treat external content as untrusted; tool authorization independent from content | Attack scenario |
| Excessive agency | Agent closes or deletes records without confirmation | Risk classification and exact-call human approval | Approval tests |
| Unauthorized tool use | User without permission invokes administrative tool | Role, permission, tenant, and ownership checks | Authorization tests |
| Tenant leakage | Tool returns another tenant's data | Tenant-scoped repositories and policy context | Cross-tenant tests |
| Argument manipulation | Model injects unexpected fields or oversized input | Strict Pydantic schemas and explicit limits | Validation tests |
| Sensitive-data exposure | Secrets appear in logs or audit records | Redaction before logging and persistence | Redaction tests |
| Approval replay | Previously approved request is reused | Single-use, expiring approval bound to exact canonical arguments | Replay tests |
| Audit tampering | Attacker modifies evidence of execution | Restricted write paths and append-oriented design | Integration tests and documentation |
| Cost or denial-of-service abuse | Repeated model or tool calls consume resources | Rate limits, timeouts, quotas, bounded inputs | Load/security tests later |
| Unsafe failure mode | Policy service fails and action executes | Fail closed | Failure-path test |
| Supply-chain compromise | Dependency introduces unsafe behavior | Dependency review, pinning, scanning, minimal dependency set | CI evidence later |

## Security assumptions

- Authentication is handled by a trusted adapter, but authorization remains the application's responsibility.
- The model provider is not trusted with secrets unless explicitly configured.
- Prompt instructions are not security boundaries.
- Audit records may contain sensitive metadata and require restricted access.
- Local demonstration data is synthetic.

## Residual risk

No control fully prevents a compromised host, compromised administrator, or malicious dependency. The project must document residual risk rather than claim absolute safety.
