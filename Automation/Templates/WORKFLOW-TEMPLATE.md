# Workflow Template

## 1. Purpose
- Workflow name:
- Business/technical problem:
- Owner:
- Version/status:

## 2. Trigger and contract
- Trigger: manual / schedule / webhook / event / queue
- Input schema:
- Output schema:
- Validation rules:
- Idempotency key:

## 3. Steps
| Step | Action | Input | Output | Failure route |
|---|---|---|---|---|
| 1 | Validate request | Raw input | Validated input | Reject/quarantine |
| 2 | Execute task | Validated input | Result | Retry/dead-letter |
| 3 | Verify result | Result | Verified result | Human review |
| 4 | Persist and report | Verified result | Receipt/audit event | Alert |

## 4. Reliability
- Timeout:
- Retry count/backoff:
- Rate/concurrency limits:
- Dead-letter queue:
- Compensation/rollback:
- Duplicate-event handling:

## 5. Security and governance
- Identity/authentication:
- Least-privilege permissions:
- Secrets reference (never secret value):
- PII/data classification:
- Human approval required for:
- Audit events:
- Retention/deletion:

## 6. Operations and tests
- Metrics/traces/logs:
- Alert conditions:
- Unit/integration/end-to-end tests:
- Failure-injection tests:
- Deployment/rollback:
- Cost ceiling:
