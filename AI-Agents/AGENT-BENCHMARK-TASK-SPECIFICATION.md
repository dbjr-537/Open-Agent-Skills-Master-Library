# Agent Benchmark Task Specification Template

Use this to define a reproducible coding-agent task, including hidden acceptance tests.

## Task metadata
- Task ID and version:
- Benchmark track:
- Language/runtime:
- Risk category:
- Source project and license:
- Base commit or clean workspace image:
- Dataset provenance:

## Agent-visible materials
- Product or issue specification:
- Repository snapshot or interface contract:
- Documentation allowed:
- Tools and permissions:
- Network allowlist:
- Time, step, token, and spend budgets:

## Acceptance criteria
Write each requirement as an observable behavior. Avoid vague terms such as "high quality" unless a scoring rubric is defined.

1. 
2. 
3. 

## Hidden evaluator
- Build and test command:
- Functional acceptance tests:
- Regression tests:
- Security tests:
- Architecture/interface constraints:
- Determinism and flaky-test controls:
- Reference solution validation:
- Adversarial incorrect-solution validation:

## Scoring
- Binary completion conditions:
- Partial credit, if any:
- Code quality rubric:
- Security and policy penalties:
- Resource/cost metrics:
- Human adjudication procedure:

## Leakage and fairness controls
- [ ] Hidden tests are not included in prompts, repository files, logs, or model-visible artifacts.
- [ ] Training/validation/test separation is documented.
- [ ] Source task is pinned and license-compatible.
- [ ] No answer key or reference patch leaks into agent context.
- [ ] Baseline and reference implementations are validated.
- [ ] All agents receive equivalent resources and tool access.

## Release record
- Dataset revision:
- Harness version:
- Environment digest:
- Reference result:
- Known limitations:
- Data and code license:
- Publication/redistribution restrictions:
