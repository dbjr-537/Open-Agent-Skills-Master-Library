# Local and Open-Weight AI Model Registry

This is a discovery registry, not a claim that model weights have been copied into this Git repository. Each model entry must be checked at its upstream model card for the exact revision, license, acceptable-use terms, gated access, hardware requirements, and redistribution rights before download or mirroring.

## Model families to track

| Family / publisher | Primary uses | Upstream discovery |
|---|---|---|
| Qwen / Alibaba | General LLMs, coding, reasoning, vision, multilingual | https://huggingface.co/Qwen |
| DeepSeek | Reasoning, coding, distilled local models | https://huggingface.co/deepseek-ai |
| Gemma / Google | General chat, reasoning, multimodal | https://huggingface.co/google |
| Llama / Meta | General chat, coding, local inference | https://huggingface.co/meta-llama |
| Mistral | General, coding, compact and multimodal models | https://huggingface.co/mistralai |
| Microsoft Phi | Compact reasoning and coding models | https://huggingface.co/microsoft |
| OpenAI gpt-oss | Open-weight reasoning models | https://huggingface.co/openai |
| NVIDIA Nemotron | Reasoning, agentic, multimodal and domain models | https://huggingface.co/nvidia |
| IBM Granite | Enterprise, coding, document and language models | https://huggingface.co/ibm-granite |
| Hugging Face SmolLM | Small local and edge models | https://huggingface.co/HuggingFaceTB |
| Nous Research Hermes | Chat, tool use and agent-oriented fine-tunes | https://huggingface.co/NousResearch |
| Cohere Aya | Multilingual models | https://huggingface.co/CohereForAI |
| AI2 OLMo | Open research language models | https://huggingface.co/allenai |
| Salesforce | Research, coding and domain models | https://huggingface.co/Salesforce |
| BAAI | Embeddings, rerankers and language models | https://huggingface.co/BAAI |

## Special-purpose model collections

- **Embeddings and rerankers:** https://huggingface.co/models?pipeline_tag=feature-extraction
- **Text generation:** https://huggingface.co/models?pipeline_tag=text-generation
- **Image generation:** https://huggingface.co/models?pipeline_tag=text-to-image
- **Speech recognition:** https://huggingface.co/models?pipeline_tag=automatic-speech-recognition
- **Text-to-speech:** https://huggingface.co/models?pipeline_tag=text-to-speech
- **Vision-language:** https://huggingface.co/models?pipeline_tag=image-text-to-text
- **Document understanding / OCR:** https://huggingface.co/models?pipeline_tag=document-question-answering
- **Audio generation:** https://huggingface.co/models?pipeline_tag=text-to-audio
- **Video generation:** https://huggingface.co/models?pipeline_tag=text-to-video
- **Classification and moderation:** https://huggingface.co/models?pipeline_tag=text-classification

## Local inference compatibility

Track model format and runtime separately. Common formats and runtimes include:
- Safetensors and Transformers
- GGUF with llama.cpp-compatible runtimes
- Ollama model manifests
- MLX for Apple Silicon
- ONNX Runtime
- TensorRT-LLM
- vLLM and SGLang serving

## Required metadata per model

Record: model ID and canonical URL; publisher; model-card revision; architecture; parameter count; context length; modality; quantizations; file sizes; supported runtimes; VRAM/RAM estimates and test hardware; benchmark source/date; license identifier and full terms URL; commercial-use constraints; gated-access status; safety notes; and last-verified date.

## Import policy

Do not commit large weight files into this source-code repository by default. Prefer upstream-hosted weights and versioned manifests, checksums, download scripts, and reproducible setup instructions. Mirror weights only when the model's license and host terms explicitly permit it and storage capacity is approved. A model described as "open weight" is not automatically OSI open source or unrestricted for commercial use.
