# AI Engineering Testing and Evaluation

A reusable quality system for models, prompts, tools, agents, retrieval, and multi-agent workflows.

## Evaluation layers

| Layer | Example checks |
|---|---|
| Unit | Deterministic functions, parsers, schemas |
| Model | Accuracy, calibration, refusal, robustness |
| Prompt | Instruction adherence, format stability, injection resistance |
| Tool | Correct selection, valid arguments, permissions |
| Retrieval | Recall@k, precision@k, freshness, citation support |
| Workflow | Completion, state transitions, recovery |
| Safety | Leakage, privilege escalation, unsafe tool use |
| Operations | Latency, throughput, availability, cost |

## Dataset record

Include stable case ID/version, task and context, expected behavior, evidence requirements, disallowed behavior, risk tier, source provenance/license constraints, expected permissions, and human-reviewed label/date. Do not put production secrets or unnecessary personal data into test sets.

## Scoring

Use task-specific criteria. Track schema validity, rubric correctness, citation precision and entailment, tool-call success, policy compliance, latency, token use, cost, and human-review disagreement. Calibrate model graders against human-reviewed samples and audit grader drift.

## Release gates

- [ ] Critical tests pass on a versioned benchmark.
- [ ] No known critical authorization or tenant-isolation defect remains.
- [ ] Prompt-injection tests cover retrieved and user-supplied content.
- [ ] Tool permissions and approval gates are verified.
- [ ] Regression results are compared with the previous release.
- [ ] Cost and latency meet budgets.
- [ ] Rollback is tested.
- [ ] Model, prompt, dataset, and tool versions are recorded.

## Candidate evaluation projects

- DeepEval: https://github.com/confident-ai/deepeval
- Inspect AI: https://github.com/UKGovernmentBEIS/inspect_ai
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Open-Instruct: https://github.com/allenai/open-instruct

Candidate references only; no upstream source code is copied into this guide.
