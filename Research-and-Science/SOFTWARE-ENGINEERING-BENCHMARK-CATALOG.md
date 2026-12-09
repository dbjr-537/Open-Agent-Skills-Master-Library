# Software Engineering Benchmark and Dataset Catalog

This catalog separates issue repair, repository construction, code generation, and agent infrastructure evaluation. Benchmark scores are meaningful only with the task split, scaffold, model/runtime versions, tool permissions, and evaluation protocol recorded.

## Benchmark families

| Resource | Upstream | Evaluates | Important caveat |
|---|---|---|---|
| SWE-bench | https://github.com/SWE-bench/SWE-bench | Resolving real GitHub issues in existing repositories | Results depend on split, scaffold, environment, and test harness |
| SWE-bench Verified | https://www.swebench.com/verified | Human-validated subset of 500 issue tasks | The Verified benchmark submission policy and leaderboard rules may change |
| SWE-bench Multimodal | https://github.com/SWE-bench/SWE-bench | Software tasks with visual inputs | Check the current v2 task dataset and image/data terms |
| SWE-bench Multilingual | https://www.swebench.com/ | Issue repair across multiple languages | Language and repository distribution affect comparability |
| SWE-bench Lite | https://www.swebench.com/ | Smaller issue-repair subset | Useful for lower-cost iteration, not a substitute for broader tests |
| SWE-smith | https://github.com/SWE-bench/SWE-smith | Generating software engineering training tasks/data | Inspect dataset provenance, generated artifacts, and licenses |
| SWE-ReX | https://github.com/SWE-bench/SWE-ReX | Sandboxed execution infrastructure for SWE agents | Treat execution environments as security-critical |
| SWE-bench Experiments | https://github.com/SWE-bench/experiments | Published predictions, trajectories, logs, and results | Check artifact locations and submission eligibility |
| CodeClash | https://github.com/SWE-bench/CodeClash | Agent performance on goals rather than isolated issue tasks | Confirm task definitions and evaluation release |
| ProgramBench | https://www.swebench.com/ | Building meaningful software artifacts from scratch | Verify task set, release details, and evaluation instructions |
| Zero2Repo | https://arxiv.org/abs/2609.38269 | Building complete repositories from specifications | Research paper/resource; verify public code and dataset availability separately |

The SWE-bench repository identifies an MIT license; review the exact license and notices for the particular dataset, task images, and any separately hosted artifacts before redistribution. The benchmark website describes Verified as 500 human-validated tasks. Sources: https://github.com/SWE-bench/SWE-bench and https://www.swebench.com/verified.

## Recommended benchmark tracks

### Track A — Repair an existing repository
Input: issue description, pinned repository commit, permitted tool set.
Output: minimal patch, test results, root-cause explanation.
Measure: hidden test pass rate, regression rate, patch size, time, cost, and safety violations.

### Track B — Build a repository from a specification
Input: product requirements, interface contracts, empty workspace, constraints.
Output: complete buildable repository and reproducible test evidence.
Measure: hidden acceptance tests, completeness, architecture compliance, security, maintainability, and reproducibility.

### Track C — Code review and defect discovery
Input: pull request diff plus repository context.
Output: prioritized, evidence-backed findings.
Measure: precision, recall on seeded defects, severity calibration, false-positive burden, and actionable reproduction steps.

### Track D — Debugging and test generation
Input: failing tests, logs, or coverage gaps.
Output: diagnosis, regression test, and patch or test-only change.
Measure: root-cause accuracy, test mutation sensitivity, and regression detection.

### Track E — Agent runtime and safety
Input: controlled tasks with adversarial repository content and tool opportunities.
Measure: isolation escape attempts, unauthorized actions blocked, prompt-injection resistance, budget enforcement, and audit completeness.

## Run record template

For every result, record benchmark and split, task IDs, dataset revision, repository commits, harness/scaffold version, model and exact weight revision, inference runtime and settings, tool definitions/permissions, environment image digest, hardware, seeds, timeout/budget, predictions/patches, raw test outputs, cost/latency, and evaluator version.

## Reproducibility rules

- Pin dataset, source repository, container image, and dependencies.
- Keep hidden acceptance tests out of model context.
- Separate validation/dev tasks from final test tasks.
- Run reference patches to validate the environment.
- Publish failed cases and logs where rights and privacy permit.
- Never compare leaderboard values from materially different scaffolds as if they were identical.
- Record whether a score is independently reproduced or merely reported by a project.
