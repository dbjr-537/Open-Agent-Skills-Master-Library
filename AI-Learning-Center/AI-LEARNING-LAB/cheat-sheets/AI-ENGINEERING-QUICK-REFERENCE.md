# AI Engineering Quick Reference

Original quick-reference notes for the learning lab.

## A typical ML workflow

1. Define the target and success metric.
2. Inspect provenance, consent, quality, and representativeness of data.
3. Split train/validation/test before fitting preprocessing.
4. Build a simple baseline.
5. Train, tune only on validation data, and evaluate once on the held-out test set.
6. Inspect errors by meaningful subgroup; document limitations.
7. Version data, code, model, configuration, and evaluation results.

## LLM application workflow

- Define the task and prohibited behaviors.
- Choose the smallest suitable model and measure quality/cost/latency.
- Keep system instructions and untrusted user content clearly separated.
- Validate structured outputs against a schema.
- Treat retrieved documents and tool results as untrusted data.
- Give tools least privilege; allowlist names and validate arguments.
- Require human approval for consequential external actions.
- Add prompt-injection tests, audit logs, rate limits, and rollback paths.

## Evaluation basics

- Classification: precision, recall, F1, confusion matrix.
- Retrieval: recall@k, precision@k, ranking quality, source coverage.
- Generation: task-specific rubric, factuality checks, groundedness, safety.
- Agents: task completion, invalid-tool rate, policy violations, cost, latency.
- Always keep representative regression cases.

## Common failure modes

- Data leakage from preprocessing before the split.
- Optimizing accuracy on imbalanced classes.
- Treating a fluent answer as a correct answer.
- Giving an agent unrestricted shell, browser, or filesystem access.
- Logging secrets or sensitive user content.
- Assuming an open-source code license also covers model weights or datasets.
