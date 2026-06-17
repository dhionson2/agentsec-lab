# Contributing

Thank you for considering a contribution to AgentSec Lab.

## Before coding

- Read `AGENTS.md`.
- Read the relevant documentation and active specification.
- Create or update a change specification for relevant work.
- Keep changes small and focused.
- Include security-negative tests where applicable.

## Quality requirements

Contributions should pass the repository's configured checks, expected to include:

```bash
ruff check .
ruff format --check .
mypy .
pytest
```

## Security-sensitive changes

Changes to tools, policies, approvals, authentication, authorization, tenant isolation, redaction, audit behavior, or model integrations must update the threat model or security-control documentation.

Do not include real credentials, production data, or personal data in issues, tests, examples, or pull requests.
