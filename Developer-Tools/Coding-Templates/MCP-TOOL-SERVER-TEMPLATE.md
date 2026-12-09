# MCP Tool Server Design Template

Use this when creating a Model Context Protocol server or adding tools to one.

## Server definition

- Server name/version:
- Maintainer:
- Runtime and SDK:
- Transport(s):
- Authentication:
- Deployment boundary:
- Intended clients:
- Data classification:

## Per-tool contract

| Field | Required detail |
|---|---|
| Name | Stable, namespaced identifier |
| Purpose | One narrow operation |
| Input schema | Typed fields, bounds, enums, required values |
| Output schema | Stable structured result |
| Authorization | Roles, tenant scope, resource ownership |
| Side effects | Read-only, reversible, consequential |
| Failure modes | Safe error codes and retry guidance |
| Audit fields | Actor, request ID, target, outcome |

## Security requirements

- Expose only the tools required for the use case.
- Validate arguments server-side and reject unexpected fields where practical.
- Authenticate and authorize independently of the model.
- Scope credentials to minimum resources and operations.
- Keep secrets out of prompts, tool descriptions, logs, and errors.
- Apply request-size, rate, time, and concurrency limits.
- Treat webpages, documents, and tool output as untrusted data.
- Separate read tools from write tools; require human confirmation for high-impact actions.
- Test tenant isolation and authorization denial.
- Pin and review dependencies and security advisories.

Prefer small deterministic tools. Avoid unrestricted shell, arbitrary SQL, or unrestricted filesystem access. Provide dry-run or preview behavior for consequential writes.

## Test plan

- Schema and malformed-payload tests
- Authentication, authorization, and tenant-isolation tests
- Prompt-injection and malicious-output tests
- Timeout, cancellation, and retry tests
- Audit completeness and redaction tests
- Compatibility tests against supported MCP clients

## Release checklist

- [ ] Tool schemas and examples documented
- [ ] Least-privilege permissions configured
- [ ] Side effects disclosed
- [ ] Human approval enforced where required
- [ ] Errors are safe and machine-readable
- [ ] Logs include audit metadata without secrets
- [ ] Versioning and compatibility policy defined
- [ ] License and third-party notices included
