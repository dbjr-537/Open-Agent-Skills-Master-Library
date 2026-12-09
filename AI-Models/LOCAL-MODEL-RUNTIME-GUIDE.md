# Local AI Models & Inference Runtime Guide

## Model discovery
Use Hugging Face Hub model cards and repository release pages. Record exact model revision, license, model-weight terms, parameter count, architecture, quantization, context length, supported modalities, training disclosures and hardware requirements.

## Runtime candidates
| Runtime | Primary use | Upstream |
|---|---|---|
| Ollama | Simple local model management and API | https://github.com/ollama/ollama |
| llama.cpp | CPU/GPU quantized inference, GGUF | https://github.com/ggml-org/llama.cpp |
| vLLM | High-throughput GPU model serving | https://github.com/vllm-project/vllm |
| SGLang | Efficient serving and structured generation | https://github.com/sgl-project/sglang |
| MLX | Apple silicon inference and fine-tuning | https://github.com/ml-explore/mlx |
| Unsloth | Efficient fine-tuning | https://github.com/unslothai/unsloth |

## Selection checklist
- Target hardware, available RAM/VRAM and storage.
- Model license and commercial permissions.
- Quantization quality versus memory/latency.
- Context window and actual workload.
- Tool calling, structured output and multimodal support.
- Throughput, concurrency, batching and API compatibility.
- Security updates, telemetry behavior and data residency.

Never assume that “open weights” means unrestricted open source. Check model license, training data terms and each runtime's license independently.
