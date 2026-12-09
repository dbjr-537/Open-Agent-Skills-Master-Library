# AI Agent Design Template

## Mission and boundaries
- Agent name:
- User problem:
- In-scope tasks:
- Prohibited tasks:
- Success criteria:

## Architecture
- Model/provider and exact model revision:
- Agent framework:
- Planner/executor pattern:
- Tools and schemas:
- Memory scope and storage:
- State persistence:
- Retrieval/data sources:
- Human review path:

## Runtime policy
- Maximum steps/tool calls:
- Timeout:
- Token and spend budget:
- Retry/backoff:
- Allowed network destinations:
- Allowed file paths:
- Concurrency:

## Trust and permissions
Treat user input, retrieved documents, tool output and model output as untrusted. Apply least privilege, validate every tool argument, and separate read from write permissions. Require approval before consequential external writes.

## Evaluation and operations
Test task success, factuality, tool selection, schema validity, prompt-injection resistance, privacy leakage, latency, cost and recovery from tool failures. Document container/runtime, secrets manager, logging/tracing, metrics/alerts, versioning/rollback, incident response and retention.
