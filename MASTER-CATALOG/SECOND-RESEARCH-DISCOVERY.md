# Second Research Pass — AI Ecosystem Discovery
Date: 2026-12-08
Status: Discovery/catalogue only; these projects have NOT yet been imported by this research pass.

This pass broadens the collection beyond skills to local AI, coding agents, LLM runtimes, model hubs, Python libraries, RAG, document processing, multimodal generation, observability, and evaluation.

## High-value ecosystem indexes

- https://github.com/glincker/awesome-selfhosted-ai — 309-project directory spanning agents, coding assistants, document AI/OCR, training, local inference, MCP, RAG, observability, speech, vision, and chat interfaces. Use as a discovery index; import each upstream project separately after checking its own license.
- https://github.com/kyrolabs/awesome-agents — broad AI agent directory; useful for discovering agent frameworks and memory systems.
- https://github.com/rafska/awesome-local-llm — local LLM tools, runtimes, MCP, and RAG discovery.
- https://github.com/sam-blackfly/awesome-llm-tools — local inference, agent frameworks, vector stores, fine-tuning and developer tooling.
- https://github.com/verkavo/awesome-ai-devtools-1 — AI developer tools directory including coding agents, IDE assistants, MCP, evals, observability and security.

## Local model runtimes and model integration

- https://github.com/ggml-org/llama.cpp — local inference across CPU/GPU hardware; supports local OpenAI-compatible serving.
- https://github.com/ollama/ollama — local model runtime and model distribution workflow.
- https://github.com/vllm-project/vllm — high-throughput model serving.
- https://github.com/sgl-project/sglang — LLM serving and execution framework.
- https://github.com/ml-explore/mlx — Apple silicon machine-learning framework.
- https://github.com/ml-explore/mlx-lm — LLM inference and fine-tuning on Apple silicon.
- https://github.com/huggingface/transformers — model architectures, inference and training ecosystem.
- https://github.com/huggingface/trl — post-training and alignment methods.
- https://github.com/unslothai/unsloth — efficient fine-tuning workflows.
- https://github.com/axolotl-ai-cloud/axolotl — configurable LLM fine-tuning.

## Coding agents and developer automation

- https://github.com/All-Hands-AI/OpenHands — software-development agents in sandboxed environments.
- https://github.com/Aider-AI/aider — terminal-based AI pair programming.
- https://github.com/cline/cline — IDE coding agent.
- https://github.com/continuedev/continue — IDE assistants and model integrations.
- https://github.com/block/goose — extensible local/on-machine agent.
- https://github.com/anomalyco/opencode — terminal coding agent.
- https://github.com/sweepai/sweep — coding agent and repository automation.
- https://github.com/SWE-agent/SWE-agent — software engineering agent for issue resolution.
- https://github.com/browser-use/browser-use — browser automation for LLM agents.
- https://github.com/microsoft/playwright — browser automation foundation; useful for agent integrations.

## Agent frameworks, orchestration and memory

- https://github.com/langchain-ai/langchain — LLM application framework.
- https://github.com/langchain-ai/langgraph — stateful agent orchestration.
- https://github.com/crewAIInc/crewAI — multi-agent orchestration.
- https://github.com/microsoft/autogen — agent conversation and orchestration framework.
- https://github.com/agno-agi/agno — Python agent framework.
- https://github.com/pydantic/pydantic-ai — typed, model-agnostic Python agent framework.
- https://github.com/agentscope-ai/agentscope — agent development framework.
- https://github.com/letta-ai/letta — stateful agents and memory.
- https://github.com/mem0ai/mem0 — memory layer for AI applications.
- https://github.com/cognee-ai/cognee — knowledge and memory engine.
- https://github.com/volcengine/OpenViking — context database for agent memory, retrieval and skills.

## RAG, vector databases and document AI

- https://github.com/run-llama/llama_index — data framework for LLM applications.
- https://github.com/deepset-ai/haystack — search and RAG pipelines.
- https://github.com/chroma-core/chroma — embedding database.
- https://github.com/qdrant/qdrant — vector search engine.
- https://github.com/milvus-io/milvus — vector database.
- https://github.com/pgvector/pgvector — vector similarity for PostgreSQL.
- https://github.com/PathwayML/pathway — data pipelines and RAG.
- https://github.com/docling-project/docling — document conversion and extraction.
- https://github.com/microsoft/markitdown — Office/PDF/image-to-Markdown conversion.
- https://github.com/VikParuchuri/marker — document/PDF to Markdown and structured output.
- https://github.com/Unstructured-IO/unstructured — document ingestion and ETL.
- https://github.com/PaddlePaddle/PaddleOCR — OCR toolkit.

## MCP, API gateways and interoperability

- https://github.com/modelcontextprotocol/servers — reference MCP server collection.
- https://github.com/modelcontextprotocol/python-sdk — Python MCP SDK.
- https://github.com/modelcontextprotocol/typescript-sdk — TypeScript MCP SDK.
- https://github.com/IBM/mcp-context-forge — MCP/API gateway and registry.
- https://github.com/BerriAI/litellm — unified LLM API proxy and SDK.
- https://github.com/Portkey-AI/gateway — LLM gateway.
- https://github.com/Helicone/helicone — LLM observability and gateway.

## Generative media and speech

- https://github.com/comfyanonymous/ComfyUI — node-based generative media workflows.
- https://github.com/AUTOMATIC1111/stable-diffusion-webui — Stable Diffusion web interface.
- https://github.com/lllyasviel/Fooocus — image generation interface.
- https://github.com/ coqui-ai/TTS — speech synthesis project; verify repository URL and current maintenance before import.
- https://github.com/SYSTRAN/faster-whisper — speech recognition inference.
- https://github.com/ggerganov/whisper.cpp — optimized Whisper inference.
- https://github.com/rhasspy/piper — local neural text-to-speech.

## GitLab-specific discoveries

- https://gitlab.com/ska-telescope/ska-ai-skills — SKAO engineering skills for AI coding assistants.
- https://gitlab.com/jhebden/skills — cross-platform skills for systems programming, security, documentation and workflows.
- https://gitlab.com/gitlab-org/ai/skills — GitLab-hosted AI skills project; inspect repository contents and license before import.
- https://gitlab.com/explore/projects/topics/local-llm — discovery index for local-LLM projects; surfaced local coding agents, inference tools and model-serving projects.
- https://gitlab.com/explore/projects/topics/ai — discovery index for GitLab AI projects and skills.

## Hugging Face model discovery and local deployment

- https://huggingface.co/models — model hub; record model card, exact revision, format, hardware needs, and license for every model.
- https://huggingface.co/docs/hub/local-apps — official local deployment guide covering llama.cpp, LM Studio, Jan, Ollama, vLLM, SGLang, MLX-LM and other runtimes.
- https://huggingface.co/docs/hub/en/agents-local — local agents connected to llama.cpp and compatible model endpoints.
- https://huggingface.co/models?pipeline_tag=text-generation — text-generation model discovery.
- https://huggingface.co/models?pipeline_tag= image-text-to-text — multimodal model discovery; validate exact URL syntax before using in automation.

## Bitbucket discovery note

Public search did not return a sufficiently reliable, curated Bitbucket AI repository index in this pass. Do not infer that no projects exist. Search Bitbucket's public repositories and API directly in a dedicated next pass, and record canonical repository URLs, default branches, license evidence, and last-activity dates before importing.

## Import and rights rules

1. Treat these lists as discovery pointers, not blanket permission to copy.
2. Import each upstream repository into its own named directory; preserve its LICENSE, NOTICE, attribution, docs, tests and source layout.
3. If license is absent, ambiguous, non-redistributable, or incompatible, record metadata and link only; do not copy source files.
4. For model repositories, store model cards, metadata, checksums/manifests, exact revisions and download instructions. Do not mirror multi-gigabyte weights into Git history by default.
5. Record model license separately from code license; check commercial-use restrictions, acceptable-use terms, gated access and redistribution clauses.
6. Do not execute imported code during ingestion. Run static checks and security review in a separate isolated stage.
7. Track each entry as DISCOVERED, LICENSE_CHECKED, QUEUED, IMPORTED, SKIPPED, FAILED, or REVIEW_REQUIRED.

## Source evidence

- Self-hosted AI project directory: https://github.com/glincker/awesome-selfhosted-ai
- GitLab SKAO skills repository: https://gitlab.com/ska-telescope/ska-ai-skills
- GitLab cross-platform skills: https://gitlab.com/jhebden/skills
- Hugging Face local model deployment: https://huggingface.co/docs/hub/local-apps
- Hugging Face local agents: https://huggingface.co/docs/hub/en/agents-local
