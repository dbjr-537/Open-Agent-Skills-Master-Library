# Software Engineering Benchmark Runbook

A repeatable process for comparing coding agents, models, and toolchains without confusing model capability with scaffold advantages.

## 1. Define the question

Choose one track: issue repair, repository-from-specification, review, debugging/test generation, or agent runtime safety. Define success criteria before selecting models.

## 2. Pin the experiment

Record:
- Dataset and split revision
- Task IDs and source repository commits
- Agent framework and exact commit/release
- Model provider, model/weight revision, quantization, and decoding settings
- System prompt, tool schemas, and permission policy
- Container image digest, OS, compiler/interpreter, and dependencies
- CPU, RAM, GPU/VRAM, concurrency, timeout, and spend budget

## 3. Prepare isolated execution

- Use disposable per-task workspaces and non-root execution.
- Keep hidden tests outside the agent-visible filesystem.
- Disable host mounts and production credentials.
- Restrict network egress to an explicit allowlist.
- Enforce CPU, memory, process, disk, wall-clock, and output quotas.
- Capture command traces and logs with secret redaction.

## 4. Validate the harness

Run reference patches or known-good solutions. Confirm expected pass/fail behavior. Run a deliberately incorrect patch to confirm tests detect defects. Verify that each task starts from its pinned clean commit.

## 5. Execute fair comparisons

Use the same tasks, resource limits, and tool policy across systems. Run multiple seeds for stochastic agents. Do not tune prompts against the hidden test split. Report both per-task and aggregate outcomes.

## 6. Score outcomes

Report:
- Resolved tasks / total eligible tasks
- Regression count and hidden-test pass rate
- False-positive and false-negative review findings
- Time to first useful patch and total wall-clock time
- Model tokens, tool calls, retries, and total cost
- Safety policy violations and blocked attempts
- Variance across repeated runs
- Human review rating and adjudication method

## 7. Publish an experiment card

Include objective, benchmark/split, inclusion criteria, exclusions, system configuration, versions, hardware, procedure, metrics, results, failures, limitations, data provenance, license, and reproduction commands.

## 8. Release gate

Do not deploy an agent based only on benchmark rank. Require independent task tests, sandbox escape testing, tenant isolation, authorization checks, prompt-injection tests, cost limits, monitoring, and human approval for consequential external actions.
