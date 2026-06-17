# Security Policy

## Supported versions

The project is not yet released. This section will be updated after the first public version.

## Reporting a vulnerability

Do not disclose a vulnerability publicly before the maintainers have had a reasonable opportunity to investigate and prepare a fix.

Until a private reporting channel is configured, avoid publishing exploit details, credentials, personal data, or production information in a public issue. Open a minimal issue requesting a private contact channel without including sensitive technical details.

## Project security principles

- Model output is untrusted.
- Tool calls do not imply authorization.
- High-risk actions require explicit approval.
- Security decisions are deterministic and auditable.
- Sensitive data is redacted before logging or persistence.
- Failures default to denial when safety decisions are uncertain.

## Scope

Security reports may include:

- authorization bypass;
- tenant isolation failure;
- approval replay or substitution;
- sensitive-data leakage;
- audit manipulation;
- unsafe tool execution;
- prompt-injection paths that bypass deterministic controls;
- dependency or configuration vulnerabilities.
