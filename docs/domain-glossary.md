# Domain Glossary

- **Agent**: Runtime component that uses a model to reason and propose actions.
- **Tool**: Typed application capability that an agent may request to execute.
- **Tool call**: A specific request containing a tool name and arguments.
- **Execution context**: Authenticated user, tenant, roles, agent, correlation ID, and other facts used for policy decisions.
- **Policy**: Deterministic rule that evaluates whether a tool call is allowed.
- **Policy decision**: `ALLOW`, `DENY`, `REQUIRE_APPROVAL`, or `LOG_ONLY`.
- **Risk level**: Classification of potential impact, initially `LOW`, `MEDIUM`, `HIGH`, and `CRITICAL`.
- **Approval**: Human decision authorizing or rejecting one exact sensitive tool call.
- **Audit event**: Structured record of an attempted action, decision, and outcome.
- **Redaction**: Removal or masking of sensitive data before storage or observation.
- **Tenant**: Isolated organization or workspace whose data must not cross boundaries.
- **Prompt injection**: Malicious or conflicting instructions intended to manipulate model behavior.
- **Excessive agency**: Granting an agent more autonomy or permissions than required.
- **Fail closed**: Denying execution when a required security decision cannot be completed safely.
