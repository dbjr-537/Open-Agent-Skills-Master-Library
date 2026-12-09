# AI Models, Skills, Agents & Automation Library

**Collection:** Open Agent Skills Master Library  
**Scope:** AI models, agent skills, coding resources, workflow automation, pipeline engineering, OCR/document intelligence, plugins, integrations, video/audio generation and production, and operations.

## How to use this catalog

This is the navigation and intake index. Each upstream project must be kept in its own source folder using the repository's source-folder convention. A catalog entry is not an import claim. Track each source as Discovered, Catalogued, Rights checked, Imported, or Reviewed.

## 1. AI models and local inference

- Hugging Face Hub — https://huggingface.co/
- Ollama — https://github.com/ollama/ollama
- llama.cpp — https://github.com/ggml-org/llama.cpp
- vLLM — https://github.com/vllm-project/vllm
- SGLang — https://github.com/sgl-project/sglang
- MLX — https://github.com/ml-explore/mlx
- Unsloth — https://github.com/unslothai/unsloth

Record exact model revision, architecture, quantization, context, hardware needs, training-data disclosures, license and commercial-use terms. Never infer a model's license from its hosting platform.

## 2. Agent skills and coding

- Anthropic skills: https://github.com/anthropics/skills
- OpenAI skills: https://github.com/openai/skills
- Hugging Face skills: https://github.com/huggingface/skills
- VoltAgent agent skills: https://github.com/VoltAgent/awesome-agent-skills
- Superpowers: https://github.com/obra/superpowers
- Claude Scientific Skills: https://github.com/K-Dense-AI/claude-scientific-skills
- Agent skill specification: https://agentskills.io/

## 3. Agent frameworks and orchestration

- LangGraph: https://github.com/langchain-ai/langgraph
- CrewAI: https://github.com/crewAIInc/crewAI
- Agno: https://github.com/agno-agi/agno
- smolagents: https://github.com/huggingface/smolagents
- Microsoft Agent Framework: https://github.com/microsoft/agent-framework
- Haystack: https://github.com/deepset-ai/haystack
- LlamaIndex: https://github.com/run-llama/llama_index
- OpenHands: https://github.com/All-Hands-AI/OpenHands

## 4. Visual workflows and automation

- n8n: https://github.com/n8n-io/n8n
- Dify: https://github.com/langgenius/dify
- Langflow: https://github.com/langflow-ai/langflow
- Activepieces: https://github.com/activepieces/activepieces
- Temporal: https://github.com/temporalio/temporal
- Apache Airflow: https://github.com/apache/airflow
- Prefect: https://github.com/PrefectHQ/prefect
- Dagster: https://github.com/dagster-io/dagster

## 5. Document processing, OCR and extraction

- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Docling: https://github.com/docling-project/docling
- Unstructured: https://github.com/Unstructured-IO/unstructured
- Tesseract OCR: https://github.com/tesseract-ocr/tesseract
- Marker: https://github.com/datalab-to/marker
- OCRmyPDF: https://github.com/ocrmypdf/OCRmyPDF
- Apache Tika: https://github.com/apache/tika

## 6. Plugins, MCP servers, APIs and integrations

- Model Context Protocol: https://github.com/modelcontextprotocol
- Official MCP servers: https://github.com/modelcontextprotocol/servers
- LiteLLM: https://github.com/BerriAI/litellm
- Browser Use: https://github.com/browser-use/browser-use
- Playwright: https://github.com/microsoft/playwright
- Firecrawl: https://github.com/firecrawl/firecrawl

## 7. AI video creation and production

### Generation models and inference
- Wan 2.2: https://github.com/Wan-Video/Wan2.2
- LTX-Video: https://github.com/Lightricks/LTX-Video
- HunyuanVideo: https://github.com/Tencent-Hunyuan/HunyuanVideo
- Mochi: https://github.com/genmoai/mochi
- Open-Sora: https://github.com/hpcaitech/Open-Sora
- CogVideo: https://github.com/THUDM/CogVideo
- FastVideo: https://github.com/hao-ai-lab/fastvideo
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Diffusers: https://github.com/huggingface/diffusers

### Editing, animation and motion
- Blender: https://github.com/blender/blender
- Kdenlive: https://github.com/KDE/kdenlive
- Shotcut: https://github.com/mltframework/shotcut
- FFmpeg: https://github.com/FFmpeg/FFmpeg
- OpenCV: https://github.com/opencv/opencv
- LivePortrait: https://github.com/KwaiVGI/LivePortrait
- MuseTalk: https://github.com/TMElyralab/MuseTalk
- MediaPipe: https://github.com/google-ai-edge/mediapipe
- MMPose: https://github.com/open-mmlab/mmpose

See [video generation models](../AI-Video/VIDEO-GENERATION-MODEL-CATALOG.md), [editing and compositing](../AI-Video/VIDEO-EDITING-AND-COMPOSITING-CATALOG.md), [animation/lip-sync/motion](../AI-Video/ANIMATION-LIPSYNC-AND-MOTION-CATALOG.md), [local production pipeline](../AI-Video/LOCAL-VIDEO-PRODUCTION-PIPELINE-TEMPLATE.md), [dataset provenance](VIDEO-DATASET-PROVENANCE.md), and [evaluation runbook](VIDEO-MODEL-EVALUATION-RUNBOOK.md).

## 8. Templates and original engineering work

- `Automation/Templates/` — reusable automation blueprints.
- `Developer-Tools/Coding-Templates/` — code scaffolds and test harnesses.
- `Research-and-Science/` — research provenance, benchmark and evaluation plans.
- `AI-Video/` — video model, production, animation and editing catalogs/templates.

## 9. Management, operations and governance

Catalog tenant/workspace isolation, identity and access management, RBAC, approval gates, quotas, budgets, model routing, observability, tracing, evaluation, incident response, versioning, rollback, backups, retention, audit logs, and software supply-chain controls.

## 10. Source intake checklist

1. Confirm canonical upstream repository and owner.
2. Check activity, releases, maintenance, security advisories and dependencies.
3. Read LICENSE, NOTICE, copyright headers, model cards and terms.
4. Record exact commit/tag and date inspected.
5. Import only when redistribution rights permit; otherwise retain metadata and link.
6. Preserve original project structure and notices.
7. Add local installation, compatibility and test documentation.
8. Review secrets, unsafe defaults, network behavior and dependency risks before execution.
9. Mark import status accurately in SOURCE-REGISTER.md and IMPORT-LOG.md.

## Status

This index and the local templates are original catalog/engineering material. Linked upstream repositories are discovery leads unless the import log explicitly records a successful import.
