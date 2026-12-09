# Local Inference Runtime Matrix

This matrix identifies runtimes to evaluate for serving or running coding and general-purpose local models. Compatibility changes quickly; check current release notes, model architecture support, and hardware backend before deployment.

| Runtime | Upstream | Primary role | Hardware / formats to check | Operational notes |
|---|---|---|---|---|
| llama.cpp | https://github.com/ggml-org/llama.cpp | Portable inference and local server | GGUF; CPU and supported GPU backends | Strong option for quantized local inference; exact backend depends on build and GPU |
| Ollama | https://github.com/ollama/ollama | Simple local model manager and API | Supported model families and quantized packages | Convenient developer API; inspect model packaging and API compatibility |
| vLLM | https://github.com/vllm-project/vllm | High-throughput serving | CUDA/ROCm and supported model architectures | Good candidate for multi-user serving; version/model support matrix matters |
| SGLang | https://github.com/sgl-project/sglang | High-performance serving and structured generation | GPU backend, architecture, parallelism | Evaluate tool-call and structured-output behavior with target model |
| MLX | https://github.com/ml-explore/mlx | Apple silicon local inference and ML | Apple silicon, MLX model conversions | Apple-hardware focused; verify model conversion and memory behavior |
| ExLlamaV2 | https://github.com/turboderp-org/exllamav2 | Quantized GPU inference | Supported quantization formats and NVIDIA GPU | Specialized quantized inference; check maintenance and supported architecture |
| TensorRT-LLM | https://github.com/NVIDIA/TensorRT-LLM | Optimized NVIDIA deployment | NVIDIA GPU generations, CUDA/TensorRT versions | Powerful but more operationally complex; validate build matrix and licensing |
| LM Studio | https://lmstudio.ai/ | Desktop model discovery and local serving | Supported desktop OS, model formats, GPU offload | Desktop application; verify current terms and enterprise use separately |
| Transformers | https://github.com/huggingface/transformers | Model loading, research and inference | Model architecture, PyTorch/accelerator stack | Broad compatibility; production serving may need a dedicated server |

## Deployment decision checklist

- [ ] Exact model revision and license recorded.
- [ ] Runtime supports the architecture and model's tokenizer/chat template.
- [ ] Runtime version and backend documented.
- [ ] GPU driver, CUDA/ROCm/Metal versions pinned.
- [ ] Model format and quantization method recorded.
- [ ] Model weights, KV cache, runtime overhead, and concurrent requests fit available memory.
- [ ] Benchmark with actual prompts, codebase size, tool calls, and expected context length.
- [ ] Expose service only on intended network interfaces.
- [ ] Authentication and API keys enabled for shared services.
- [ ] Rate limits, request limits, logs, and usage budgets configured.
- [ ] Untrusted code execution isolated from inference host.
- [ ] Model downloads and runtime images are pinned and integrity checked.

## Memory planning (estimates, not guarantees)

For a dense model, raw weight memory is approximately parameter_count × bytes_per_parameter. A 4-bit representation is nominally around 0.5 bytes per parameter, but actual files and runtime use more due to scales, metadata, unquantized layers, alignment, and format overhead.

Total runtime memory also includes KV cache, activations, CUDA/Metal/runtime allocations, and batching. KV cache grows with context length, number of concurrent sequences, layer count, attention configuration, and cache precision. Mixture-of-experts models may activate fewer parameters per token, but all or a large portion of expert weights may still need to be resident or efficiently offloaded.

Do not use a simple “parameters × 0.5” estimate as a purchase specification. Measure the exact quantized artifact and target runtime with representative prompts.

## Useful official references

- NVIDIA inference backends overview: https://developer.nvidia.com/ai-apps-for-rtx-pcs/inference-backends
- llama.cpp quantization documentation: https://github.com/ggml-org/llama.cpp
- Hugging Face model documentation: https://huggingface.co/docs/transformers
- vLLM supported models: https://docs.vllm.ai/
- SGLang documentation: https://docs.sglang.ai/
- Ollama documentation: https://docs.ollama.com/

## Local hardware profile template

- Host / OS:
- CPU:
- System RAM:
- GPU(s):
- Total VRAM:
- Driver / accelerator stack:
- Storage available for model cache:
- Runtime and version:
- Model and exact revision:
- Quantization and artifact size:
- Context length tested:
- Concurrent sequences:
- Peak VRAM / RAM observed:
- Tokens per second (prefill / decode):
- First-token latency:
- Tool-call success rate:
- Test date and workload:
