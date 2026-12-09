# Expanded AI Ecosystem Catalog

This is a discovery catalog for the expanded scope requested: coding and Python libraries, local AI, model weights, LLMs, agents, GenAI, bots, APIs, and data infrastructure.

**Status:** links catalogued; source code and model weights are not yet copied. Each entry needs a license, provenance, revision, and redistribution check before bulk import.

## Coding agents and developer tools

| Project | Upstream |
|---|---|
| OpenCode | https://github.com/anomalyco/opencode |
| Aider | https://github.com/Aider-AI/aider |
| Continue | https://github.com/continuedev/continue |
| Cline | https://github.com/cline/cline |
| Roo Code | https://github.com/RooVetGit/Roo-Code |
| Tabby | https://github.com/TabbyML/tabby |
| SWE-agent | https://github.com/SWE-agent/SWE-agent |
| OpenHands | https://github.com/All-Hands-AI/OpenHands |

## Local model runtimes, inference, and self-hosting

| Project | Upstream |
|---|---|
| Ollama | https://github.com/ollama/ollama |
| llama.cpp | https://github.com/ggml-org/llama.cpp |
| vLLM | https://github.com/vllm-project/vllm |
| SGLang | https://github.com/sgl-project/sglang |
| LocalAI | https://github.com/mudler/LocalAI |
| Open WebUI | https://github.com/open-webui/open-webui |
| text-generation-webui | https://github.com/oobabooga/text-generation-webui |
| MLC LLM | https://github.com/mlc-ai/mlc-llm |
| MLX | https://github.com/ml-explore/mlx |
| ExLlamaV2 | https://github.com/turboderp/exllamav2 |
| KoboldCpp | https://github.com/LostRuins/koboldcpp |
| TGI | https://github.com/huggingface/text-generation-inference |

## Model hubs, model libraries, and training

| Project | Upstream |
|---|---|
| Hugging Face Transformers | https://github.com/huggingface/transformers |
| Hugging Face Hub | https://github.com/huggingface/huggingface_hub |
| Diffusers | https://github.com/huggingface/diffusers |
| PEFT | https://github.com/huggingface/peft |
| TRL | https://github.com/huggingface/trl |
| Sentence Transformers | https://github.com/UKPLab/sentence-transformers |
| Axolotl | https://github.com/axolotl-ai-cloud/axolotl |
| LLaMA-Factory | https://github.com/hiyouga/LLaMA-Factory |
| Unsloth | https://github.com/unslothai/unsloth |

Model families to track by individual model card and license include Llama, Qwen, Gemma, Mistral, DeepSeek, Phi, Granite, Falcon, OLMo, Whisper, and Stable Diffusion. This list is a discovery aid, not an assertion that all weights are open or redistributable. Model license and acceptable-use terms vary by exact checkpoint and version.

## Agent frameworks and orchestration

| Project | Upstream |
|---|---|
| LangChain | https://github.com/langchain-ai/langchain |
| LangGraph | https://github.com/langchain-ai/langgraph |
| LlamaIndex | https://github.com/run-llama/llama_index |
| CrewAI | https://github.com/crewAIInc/crewAI |
| Microsoft AutoGen | https://github.com/microsoft/autogen |
| smolagents | https://github.com/huggingface/smolagents |
| Dify | https://github.com/langgenius/dify |
| Flowise | https://github.com/FlowiseAI/Flowise |
| Langflow | https://github.com/langflow-ai/langflow |
| Semantic Kernel | https://github.com/microsoft/semantic-kernel |
| Haystack | https://github.com/deepset-ai/haystack |

## APIs, gateways, and Python SDKs

| Project | Upstream |
|---|---|
| LiteLLM | https://github.com/BerriAI/litellm |
| OpenAI Python SDK | https://github.com/openai/openai-python |
| Anthropic Python SDK | https://github.com/anthropics/anthropic-sdk-python |
| Google Gen AI Python SDK | https://github.com/googleapis/python-genai |
| Hugging Face Hub | https://github.com/huggingface/huggingface_hub |
| FastAPI | https://github.com/fastapi/fastapi |
| Pydantic | https://github.com/pydantic/pydantic |
| MCP Python SDK | https://github.com/modelcontextprotocol/python-sdk |

## Bots, workflow automation, and integrations

| Project | Upstream |
|---|---|
| n8n | https://github.com/n8n-io/n8n |
| Rasa | https://github.com/RasaHQ/rasa |
| Botpress | https://github.com/botpress/botpress |
| Home Assistant | https://github.com/home-assistant/core |
| browser-use | https://github.com/browser-use/browser-use |
| Playwright | https://github.com/microsoft/playwright |
| Composio | https://github.com/ComposioHQ/composio |

## Data, retrieval, and vector databases

| Project | Upstream |
|---|---|
| Chroma | https://github.com/chroma-core/chroma |
| Qdrant | https://github.com/qdrant/qdrant |
| Milvus | https://github.com/milvus-io/milvus |
| Weaviate | https://github.com/weaviate/weaviate |
| FAISS | https://github.com/facebookresearch/faiss |
| LlamaIndex | https://github.com/run-llama/llama_index |
| Unstructured | https://github.com/Unstructured-IO/unstructured |
| Docling | https://github.com/docling-project/docling |

## Generative media and multimodal

| Project | Upstream |
|---|---|
| ComfyUI | https://github.com/comfyanonymous/ComfyUI |
| Hugging Face Diffusers | https://github.com/huggingface/diffusers |
| Whisper | https://github.com/openai/whisper |
| whisper.cpp | https://github.com/ggml-org/whisper.cpp |
| AudioCraft | https://github.com/facebookresearch/audiocraft |
| Coqui TTS | https://github.com/coqui-ai/TTS |

## Import checklist

For every source repository:
- Preserve the complete upstream directory structure, documentation, examples, tests, scripts, assets, and notices where permitted.
- Record canonical URL, owner/repository, source commit or release tag, import date, declared license, and import result.
- If the repository has no license or redistribution is unclear, catalog the URL and metadata only.
- Keep proprietary, gated, or non-redistributable model weights out of this Git repository; link to their official model cards.
- Never include API keys, tokens, credentials, private endpoints, or personal data.
- After intake, scan dependencies and scripts, assess maintenance and compatibility, then deduplicate without deleting upstream provenance.
