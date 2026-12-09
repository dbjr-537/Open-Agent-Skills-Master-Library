# Local Coding Model Evaluation

Evaluate local code models against the actual languages, repositories, and tasks the engineering team uses. Parameter count and benchmark headlines alone are insufficient.

## Candidate runtime layer

- Ollama: https://github.com/ollama/ollama
- llama.cpp: https://github.com/ggml-org/llama.cpp
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
- MLX: https://github.com/ml-explore/mlx

These are inference/runtime projects, not coding models. Select model weights separately and review the exact model license and usage terms.

## Model evaluation dimensions

| Dimension | What to measure |
|---|---|
| Code generation | Compiles, tests pass, acceptance criteria met |
| Repository understanding | Correct files and symbols identified |
| Editing | Minimal diff, preserves existing conventions |
| Debugging | Root-cause accuracy and reproducible fix |
| Tool use | Correct commands, arguments, and stopping behavior |
| Context | Performance as repository context grows |
| Reliability | Repeated-run variance and malformed output |
| Security | Refuses secret exposure and unsafe actions |
| Performance | Tokens/sec, time-to-first-token, end-to-end latency |
| Resource use | VRAM/RAM, disk, CPU/GPU utilization |
| Cost | Hardware amortization, energy, provider fees |

## Benchmark design

Create a private, versioned test set from representative internal tasks. Include bug fixes, feature additions, refactors, test generation, documentation changes, and code review. Keep held-out tests hidden from the model. Use reproducible containers and pinned dependencies.

For each run record:
- Model name, exact weight revision, quantization, and license
- Runtime/version and inference settings
- Hardware, memory, and power limits
- Prompt/system policy and tool definitions
- Repository commit and task ID
- Patch, tests, tool trace, latency, and token counts
- Human evaluation and failure category

## Deployment gates

Do not enable autonomous writes because a model performs well on one benchmark. Require sandboxing, tool allowlists, tenant isolation, budget limits, regression evaluation, auditability, and human review of external changes.
