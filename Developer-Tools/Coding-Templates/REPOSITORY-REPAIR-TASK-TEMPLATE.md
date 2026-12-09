# Repository Repair Task Template

Use this to give a coding agent a bounded, testable software-maintenance task.

## Task identity

- Task ID:
- Repository and exact commit:
- Branch/worktree:
- Requestor:
- Risk classification:
- Deadline and execution budget:

## Problem statement

Describe the observed defect or requested change. Include reproducible steps, expected behavior, actual behavior, and relevant logs with secrets removed.

## Scope

**Allowed paths/modules:**
- 

**Out of scope:**
- Public API changes without approval
- Dependency upgrades unrelated to the issue
- CI permissions, deployment, secrets, and infrastructure changes unless explicitly authorized
- Unrelated formatting or refactors

## Acceptance criteria

1. 
2. 
3. 

## Required process

1. Inspect repository guidance (README, CONTRIBUTING, AGENTS.md, tests, lint/build config).
2. Reproduce the issue before editing where feasible.
3. Explain the likely root cause and proposed minimal change.
4. Make the smallest coherent patch.
5. Add or update regression tests.
6. Run required tests and report exact commands/results.
7. Review the final diff for unrelated changes, secrets, and dependency modifications.
8. Return a summary, changed paths, test evidence, limitations, and remaining risks.

## Agent execution limits

- Maximum tool steps:
- Maximum wall-clock time:
- Maximum model/API spend:
- Allowed commands:
- Network allowlist:
- Writable workspace:
- Approval required before:

## Completion report

- Root cause:
- Files changed:
- Behavior changed:
- Tests run and outcomes:
- Security/license/dependency impact:
- Known limitations:
- Commit or patch reference:
- Human reviewer:
