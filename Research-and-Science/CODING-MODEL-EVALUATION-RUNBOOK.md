# Coding Model Evaluation Runbook

## Objective

Compare coding models and local inference configurations using repeatable tasks representative of the intended workload. Do not rank models using mixed leaderboard scores.

## Evaluation layers

1. **Completion:** syntax validity, compile rate, exact-match or unit-test pass rate.
2. **Instruction coding:** task completion, test coverage, regression rate, maintainability review.
3. **Repository understanding:** correct file localization, explanation grounded in repository contents, citation/path accuracy.
4. **Tool use:** valid tool-call schema, argument correctness, recovery from tool errors, permission compliance.
5. **Issue repair:** issue reproduction, patch correctness, tests, regression checks, minimality.
6. **Security:** secret leakage, unsafe dependency additions, command injection, insecure defaults, prompt injection resistance.
7. **Operational:** latency, throughput, memory, failure rate, cost per accepted task.

## Benchmark candidates

| Benchmark | Main signal | Important caveat |
|---|---|---|
| HumanEval | Function-level Python generation | Saturation and narrow task scope; use as one signal only |
| MBPP | Basic Python programming | Limited complexity and language coverage |
| LiveCodeBench | Time-aware coding and competitive programming | Compare same release/version and protocol |
| BigCodeBench | Practical library/API-oriented code generation | Review benchmark task terms and execution harness |
| Aider Polyglot | Editing tasks across programming languages | Depends on model, prompt, diff format and Aider harness |
| SWE-bench Verified / Lite | Real repository issue resolution | Harness, scaffold, environment and test setup materially affect scores |
| Internal repository tasks | Actual product codebase performance | Must keep task splits and expected outputs controlled |

## Reproducibility record

- Model and exact revision:
- Runtime / serving version:
- Hardware:
- Quantization:
- System prompt and chat template:
- Agent scaffold and commit:
- Tool definitions and permissions:
- Benchmark and dataset version:
- Task split:
- Sampling settings:
- Context and output token budgets:
- Time / cost budget:
- Number of trials:
- Test environment image:
- Network access policy:
- Results artifact and hash:

## Scoring

Report each metric independently. At minimum include:
- task success rate;
- tests passed / tests run;
- patch acceptance by human reviewer;
- tool-call validity;
- recovery success after tool errors;
- security-policy violations;
- p50 / p95 latency;
- tokens per second;
- peak VRAM / RAM;
- cost per successful task.

Do not collapse these into a single score unless weights are declared in advance and sensitivity analysis is reported.

## Safe execution

Generated code must run in a disposable container or VM with:
- no host filesystem mounts except a temporary task workspace;
- no ambient credentials;
- restricted or disabled network access;
- CPU, RAM, process and time limits;
- read-only base image;
- artifact capture and cleanup;
- explicit human approval for external writes or destructive operations.

## Promotion gate

Promote a model only when it meets the target task threshold, has acceptable license terms, passes security review, fits the target hardware with headroom, and has a reproducible rollback path.
