# AI-Assisted Code Review Checklist

Use this checklist for AI-generated patches and agent-authored pull requests.

## Correctness
- [ ] Change directly addresses stated acceptance criteria.
- [ ] Root cause is supported by reproducible evidence.
- [ ] Tests cover the defect and relevant edge cases.
- [ ] Existing behavior and public interfaces remain compatible, or changes are approved.
- [ ] Error handling, retries, timeouts, and cancellation are appropriate.

## Security and privacy
- [ ] Authorization is enforced server-side.
- [ ] Tenant and resource boundaries are preserved.
- [ ] No secrets, tokens, private keys, or personal data are added to source or logs.
- [ ] Input validation and output encoding are correct.
- [ ] No unsafe shell, SQL, deserialization, path traversal, or command injection.
- [ ] Network access and file access remain within intended boundaries.
- [ ] Dependencies and supply-chain changes are reviewed.
- [ ] Agent/tool permissions are no broader than necessary.

## Maintainability
- [ ] Diff is minimal and focused.
- [ ] Code follows repository conventions.
- [ ] Types, interfaces, comments, and docs are updated where needed.
- [ ] No unexplained generated files, binaries, or lockfile churn.
- [ ] Observability is useful without exposing sensitive data.

## Verification evidence
- [ ] Formatter and linter pass.
- [ ] Unit tests pass.
- [ ] Integration tests pass or limitations are documented.
- [ ] Static analysis/security checks run where available.
- [ ] Build/package succeeds.
- [ ] Test commands and exact outcomes are included in the PR.
- [ ] Reviewer inspected the complete diff, not just the agent's summary.

## External actions
- [ ] No deployment, publishing, remote branch mutation, or destructive action occurred without authorization.
- [ ] Human approval is recorded for consequential writes.
- [ ] Rollback or recovery plan exists where applicable.

## Reviewer disposition

- Decision: approve / request changes / reject
- Blocking findings:
- Non-blocking findings:
- Required follow-up:
- Reviewer and date:
