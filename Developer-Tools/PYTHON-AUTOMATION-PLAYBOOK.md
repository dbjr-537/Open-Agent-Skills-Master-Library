# Python Automation Engineering Playbook

A practical standard for maintainable Python services, agent tools, integrations, and repeatable automation.

## Project layout

```text
project/
  pyproject.toml
  .env.example
  src/package_name/{config.py,models.py,services/,adapters/,tools/,workflows/}
  tests/{unit/,integration/,evaluation/}
  docs/
```

Keep provider adapters, business logic, and orchestration separate. Never commit real credentials.

## Engineering sequence

1. Define inputs, outputs, invariants, and failure conditions.
2. Validate boundaries with typed schemas.
3. Implement deterministic business logic before adding an LLM.
4. Wrap external systems behind adapters with timeouts and bounded retries.
5. Add structured logs, correlation IDs, metrics, and audit events.
6. Test unit, integration, regression, security, and load behavior.
7. Add an agent only where probabilistic reasoning adds value.
8. Deploy with authentication, rate limits, quotas, and rollback.

## Reliability and safety

- Use timeouts, bounded retries with jitter, idempotency, and concurrency limits.
- Validate model output; never assume generated JSON is valid.
- Treat model-generated arguments and code as untrusted.
- Use allowlisted tools, least-privilege credentials, typed schemas, and isolated execution.
- Do not expose arbitrary shell, filesystem, network, or database access by default.
- Redact secrets and sensitive data from logs.

## Test matrix

| Layer | Checks |
|---|---|
| Unit | Pure functions, validation, business rules |
| Adapter | Provider responses, timeouts, retry mapping |
| Integration | Database, queue, API, storage contracts |
| Agent | Tool choice, arguments, stopping conditions |
| Security | Injection, authorization, data exfiltration |
| Regression | Golden cases and known failures |
| Load | Throughput, latency, concurrency, cost |

## Candidate upstream projects

- https://github.com/pydantic/pydantic
- https://github.com/fastapi/fastapi
- https://github.com/openai/openai-agents-python
- https://github.com/pydantic/pydantic-ai
- https://github.com/astral-sh/ruff
- https://github.com/pytest-dev/pytest

Discovery links only; verify current licenses and dependency terms before importing.
