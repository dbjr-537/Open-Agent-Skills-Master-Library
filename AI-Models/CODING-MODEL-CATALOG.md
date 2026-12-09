# Coding Model Catalog and Intake Framework

**Purpose:** Build a rights-aware, hardware-aware catalog of downloadable coding models and hosted coding-model APIs. This is a research index, not a leaderboard and not a claim that every model is open source.

## Core distinctions

- **Open source:** source code and other relevant materials are available under an open-source license. Model training data and weights may have separate terms.
- **Open weights:** weights can be downloaded, but training data, training code, or usage rights may be limited.
- **Source available / community license:** inspect the full custom terms; do not label as OSI-approved open source.
- **Hosted API:** model is accessed remotely; free tier, if any, is governed by provider pricing, quotas, data-use terms, and availability.

## Model-family discovery queue

Every row is a discovery lead. Confirm the exact checkpoint, current model card, tokenizer/config files, license text, supported formats, and release revision before adopting it.

| Family / project | Upstream discovery | What to evaluate | Rights / intake caution |
|---|---|---|---|
| Qwen coder families (including Qwen3-Coder-Next and later coder releases) | https://huggingface.co/Qwen ; https://github.com/QwenLM | Code generation, repository reasoning, tool calling, multilingual code, long context | License is checkpoint-specific; verify model card and LICENSE at the exact repo/revision |
| DeepSeek Coder families | https://huggingface.co/deepseek-ai ; https://github.com/deepseek-ai | Fill-in-middle, code generation, agentic coding, MoE runtime support | Do not assume all releases share the same license; verify each checkpoint |
| StarCoder / StarCoder2 | https://huggingface.co/bigcode ; https://github.com/bigcode-project | Transparent training-data provenance, FIM, language coverage | BigCode OpenRAIL-M terms are not equivalent to MIT/Apache; review use restrictions |
| CodeGemma / Gemma code-capable models | https://huggingface.co/google ; https://ai.google.dev/gemma | Completion, instruction following, small-device use | Gemma terms are distinct from Apache/MIT; preserve terms and use restrictions |
| Granite Code | https://huggingface.co/ibm-granite ; https://github.com/ibm-granite | Enterprise code tasks, tool use, language coverage | Verify each model's card and license, including bundled assets |
| Mistral Codestral / Devstral | https://huggingface.co/mistralai ; https://github.com/mistralai | FIM, IDE completion, coding agents, local small variants | Mistral model terms have changed across releases; verify exact checkpoint terms, including commercial/API conditions |
| OpenCoder | https://huggingface.co/ infly/OpenCoder | Open code-model training and data disclosures | Verify the canonical repo URL, model license, and dataset terms before import |
| Replit code models | https://huggingface.co/replit | Code completion and instruction tasks | Verify checkpoint-specific license and intended deployment terms |
| Microsoft Phi code-capable models | https://huggingface.co/microsoft | Small-model coding, edge inference | Microsoft model license is version-specific; do not infer from other Phi releases |
| Meta Code Llama / Llama code-capable models | https://huggingface.co/meta-llama | Completion, code generation, local ecosystem | Llama Community License is not Apache/MIT; assess thresholds, attribution, acceptable-use terms |
| OpenAI gpt-oss family | https://huggingface.co/openai | General reasoning and tool-use tasks that may support coding | Verify exact model card, Apache-2.0 file, and any separate components |

## Model intake record

Copy this block into a per-model metadata file:

- Canonical model name:
- Publisher / organization:
- Hugging Face or official model URL:
- Exact revision / commit:
- Release date and date inspected:
- Model architecture (dense / MoE / other):
- Total parameters and active parameters (if applicable):
- Native context window:
- Supported languages / modalities:
- Intended tasks (completion, FIM, chat, agentic tool use, review, repair):
- Prompt/chat template and tool-call format:
- Weights format and available quantizations:
- Runtime compatibility and minimum versions:
- Hardware tested (GPU, VRAM, RAM, CPU, accelerator):
- License file URL and SPDX identifier (if exact match):
- Commercial-use conditions:
- Acceptable-use / redistribution / attribution requirements:
- Training data and provenance disclosure:
- Known limitations and security concerns:
- Evaluation results, benchmark version, harness, date:
- Maintainer and issue tracker:
- Import status: discovered / catalogued / rights checked / imported / reviewed

## Model selection principles

1. Match the model to the task: autocomplete, code generation, repo-level edits, test repair, review, or autonomous multi-step work.
2. Test tool-call formatting and repository context handling, not just single-function code generation.
3. Compare results only when benchmark version, harness, scaffold, sampling, and budget are comparable.
4. Prefer models whose license and provenance can be audited for the intended deployment.
5. Include inference cost, latency, context/KV cache, and concurrency in addition to raw weights size.
6. Keep model weights and downloaded adapters in a separate cache or artifact store; do not commit large binaries into this catalog repository by default.

## Benchmarks and reference collections

- LiveCodeBench: https://github.com/LiveCodeBench/LiveCodeBench
- HumanEval: https://github.com/openai/human-eval
- MBPP: https://github.com/google-research/google-research/tree/master/mbpp
- BigCodeBench: https://github.com/bigcode-project/bigcodebench
- Aider Polyglot: https://github.com/Aider-AI/aider
- SWE-bench: https://github.com/SWE-bench/SWE-bench
- BigCode model/data resources: https://www.bigcode-project.org/

Benchmark scores are not interchangeable. HumanEval/MBPP emphasize bounded problems; LiveCodeBench adds time-aware evaluation; Aider Polyglot tests edit-oriented tasks; SWE-bench tests repository issue resolution and is strongly affected by agent harness and environment.

## Related local guides

- [Local inference runtime matrix](LOCAL-INFERENCE-RUNTIME-MATRIX.md)
- [Local coding model deployment template](../Developer-Tools/Coding-Templates/LOCAL-CODING-MODEL-DEPLOYMENT.md)
- [Coding model evaluation runbook](../Research-and-Science/CODING-MODEL-EVALUATION-RUNBOOK.md)
- [Code dataset provenance checklist](../Research-and-Science/CODE-DATASET-PROVENANCE.md)
