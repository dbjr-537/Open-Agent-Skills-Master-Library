# AI Skill Evaluation & Benchmarking

## Evaluation dimensions
1. Task usefulness: does the skill solve the intended task?
2. Completeness: prerequisites, procedure, edge cases and failure handling.
3. Executability: examples and scripts run in a clean isolated environment.
4. Maintainability: versioning, dependencies, clear ownership and change history.
5. Safety: least privilege, injection resistance, secret hygiene and side-effect control.
6. Portability: supported agents, models, operating systems and tool assumptions.
7. Cost awareness: token, API, compute and runtime limits.
8. Provenance: traceable source, license and revision.

## Test protocol
- Define a representative task dataset and expected outcomes.
- Run baseline model/agent without the skill.
- Run same model/agent with the skill.
- Repeat across multiple examples and, where practical, more than one model.
- Record exact model, prompt, skill revision, tools, environment and run configuration.
- Score success, factual correctness, schema validity, tool errors, latency, cost and unsafe side effects.
- Review failure cases manually; do not hide unsuccessful runs.

## Results record
| Field | Value |
|---|---|
| Skill/revision | |
| Model/revision | |
| Agent/runtime | |
| Dataset/version | |
| Baseline success rate | |
| Skill-assisted success rate | |
| Schema pass rate | |
| Safety test pass rate | |
| Median latency | |
| Cost per task | |
| Failure notes | |

## Release decision
A skill should not be labelled production-ready until its code and dependencies have been reviewed, its license is understood, its permissions are bounded, and its representative tests pass.
