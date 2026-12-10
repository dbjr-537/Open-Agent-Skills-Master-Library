# AI Models, Skills, Agents & Automation Library

**Collection:** Open Agent Skills Master Library  
**Scope:** AI models, agent skills, coding resources, workflow automation, pipeline engineering, OCR/document intelligence, plugins, integrations, and operations.

## How to use this catalog

This is the navigation and intake index. Each upstream project must be kept in its own source folder using the repository's source-folder convention. A catalog entry is not an import claim. Track each source as Discovered, Catalogued, Rights checked, Imported, or Reviewed.

## 1. AI models and local inference

- Hugging Face Hub — model discovery, model cards, datasets, Spaces: https://huggingface.co/
- Ollama — local model runtime and model library: https://github.com/ollama/ollama
- llama.cpp — portable quantized model inference: https://github.com/ggml-org/llama.cpp
- vLLM — high-throughput model serving: https://github.com/vllm-project/vllm
- SGLang — model serving and structured generation: https://github.com/sgl-project/sglang
- MLX — Apple silicon machine-learning framework: https://github.com/ml-explore/mlx
- Unsloth — efficient fine-tuning workflows: https://github.com/unslothai/unsloth

Record for every model: model card, exact revision, parameter count, architecture, quantization, context window, hardware needs, inference format, training-data disclosures, license, commercial-use terms, and known limitations. Never infer a model's license from its hosting platform.

## 2. Agent skills and coding

- Anthropic skills: https://github.com/anthropics/skills
- OpenAI skills: https://github.com/openai/skills
- Hugging Face skills: https://github.com/huggingface/skills
- VoltAgent agent skills index: https://github.com/VoltAgent/awesome-agent-skills
- Superpowers: https://github.com/obra/superpowers
- Claude Scientific Skills: https://github.com/K-Dense-AI/claude-scientific-skills
- Agent skill specification and discovery: https://agentskills.io/

Capture skill purpose, input/output contract, required tools, environment, security boundaries, test cases, dependencies, and license.

## 3. Agent frameworks and orchestration

- LangGraph: https://github.com/langchain-ai/langgraph
- CrewAI: https://github.com/crewAIInc/crewAI
- Agno: https://github.com/agno-agi/agno
- Hugging Face smolagents: https://github.com/huggingface/smolagents
- Microsoft Agent Framework: https://github.com/microsoft/agent-framework
- Haystack: https://github.com/deepset-ai/haystack
- LlamaIndex: https://github.com/run-llama/llama_index
- OpenHands (coding agent): https://github.com/All-Hands-AI/OpenHands

Compare state management, tool execution, retries, human approval, memory, tracing, evaluation, persistence, deployment, and license.

## 4. Visual workflows and automation

- n8n: https://github.com/n8n-io/n8n
- Dify: https://github.com/langgenius/dify
- Langflow: https://github.com/langflow-ai/langflow
- Activepieces: https://github.com/activepieces/activepieces
- Temporal: https://github.com/temporalio/temporal
- Apache Airflow: https://github.com/apache/airflow
- Prefect: https://github.com/PrefectHQ/prefect
- Dagster: https://github.com/dagster-io/dagster

Keep workflow exports, custom nodes, credentials examples (never real secrets), environment files, deployment manifests, and documentation in separate subfolders. Label source-available/fair-code terms accurately.

## 5. Document processing, OCR and extraction

- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Docling: https://github.com/docling-project/docling
- Unstructured: https://github.com/Unstructured-IO/unstructured
- Tesseract OCR: https://github.com/tesseract-ocr/tesseract
- Marker: https://github.com/datalab-to/marker
- OCRmyPDF: https://github.com/ocrmypdf/OCRmyPDF
- Apache Tika: https://github.com/apache/tika

Pipeline stages to catalog: intake, file validation, malware scanning, page rendering, OCR, layout detection, tables/forms, field extraction, normalization, confidence scoring, human review, provenance, indexing, retention, and secure deletion.

## 6. Plugins, MCP servers, APIs and integrations

- Model Context Protocol specification and SDKs: https://github.com/modelcontextprotocol
- Official MCP servers: https://github.com/modelcontextprotocol/servers
- LiteLLM gateway: https://github.com/BerriAI/litellm
- Browser Use: https://github.com/browser-use/browser-use
- Playwright: https://github.com/microsoft/playwright
- Firecrawl: https://github.com/firecrawl/firecrawl

Record scopes, permissions, authentication method, secret handling, rate limits, data egress, audit events, and whether the integration is read-only or can perform writes.

## 7. Templates and original engineering work

- `Automation/Templates/` — reusable automation blueprints.
- `Agent-Workflows/Templates/` — agent graphs and orchestration patterns.
- `Developer-Tools/Coding-Templates/` — code scaffolds and test harnesses.
- `Research-and-Science/Document-Processing-OCR/` — document pipeline design and evaluation.
- `MCP-Servers/Integration-Templates/` — MCP server and connector patterns.

## 8. Management, operations and governance

Catalog tenant/workspace isolation, identity and access management, RBAC, approval gates, quotas, budgets, model routing, observability, tracing, evaluation, incident response, versioning, rollback, backups, retention, audit logs, and software supply-chain controls.

## 9. Source intake checklist

For each candidate:
1. Confirm the canonical upstream repository and owner.
2. Check activity, releases, maintenance, open security advisories, and dependencies.
3. Read LICENSE, NOTICE, copyright headers, model card, and terms.
4. Record the exact commit/tag and date inspected.
5. Import only when redistribution rights permit; otherwise retain metadata and link.
6. Preserve original project structure and notices.
7. Add a local README describing installation, compatibility, and tests.
8. Review secrets, unsafe defaults, network behavior, and dependency risks before execution.
9. Mark import status accurately in SOURCE-REGISTER.md and IMPORT-LOG.md.

## Status

This index and the local templates are original catalog/engineering material. The linked upstream repositories are discovery leads unless the import log explicitly records a successful import.


## Local template files

- [Workflow definition template](../Automation/Templates/WORKFLOW-TEMPLATE.md)
- [Document OCR workflow template](../Automation/Templates/DOCUMENT-OCR-WORKFLOW.md)
- [Agent pipeline coding template](../Developer-Tools/Coding-Templates/AGENT-PIPELINE-TEMPLATE.md)
- [Python API automation template](../Developer-Tools/Coding-Templates/PYTHON-API-AUTOMATION-TEMPLATE.md)
- [Agent pipeline R&D template](../Agent-Workflows/PIPELINE-RD-TEMPLATE.md)
- [Document processing and OCR guide](../Research-and-Science/Document-Processing-OCR/README.md)

These are original starter templates, not imported or production-validated third-party code.

## Additional research and engineering templates

- [Skill ingestion and catalog pipeline](../AI-Agents/SKILL-INGESTION-AND-CATALOG-PIPELINE.md)
- [AI skill evaluation framework](../Research-and-Science/AI-SKILL-EVALUATION/README.md)
- [Agentic RAG workflow template](../Automation/Templates/AGENTIC-RAG-WORKFLOW.md)
- [OCR benchmark and test plan](../Research-and-Science/Document-Processing-OCR/BENCHMARK-AND-TEST-PLAN.md)

## New upstream discovery collections

- [VoltAgent Awesome Agent Skills](https://github.com/VoltAgent/awesome-agent-skills)
- [Apify Awesome Skills](https://github.com/apify/awesome-skills)
- [Skill Seekers](https://github.com/yusufkaraaslan/Skill_Seekers)
- [RAGFlow](https://github.com/ragflow/ragflow)
- [Trigger.dev](https://github.com/triggerdotdev/trigger.dev)
- [Kestra](https://github.com/kestra-io/kestra)
- [Microsoft MarkItDown](https://github.com/microsoft/markitdown)
- [Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF)


## 10. Robotics, humanoids and engineering simulation

### Middleware and control
- ROS 2: https://github.com/ros2/ros2
- ros2_control: https://github.com/ros-controls/ros2_control
- micro-ROS: https://github.com/micro-ROS
- MoveIt 2: https://github.com/moveit/moveit2
- Navigation2: https://github.com/ros-navigation/navigation2
- Open-RMF: https://github.com/open-rmf/rmf

### Physics, digital twins and robot learning
- Gazebo Sim: https://github.com/gazebosim/gz-sim
- MuJoCo: https://github.com/google-deepmind/mujoco
- Isaac Lab: https://github.com/isaac-sim/IsaacLab
- Isaac Sim: https://github.com/isaac-sim/IsaacSim
- Webots: https://github.com/cyberbotics/webots
- PyBullet: https://github.com/bulletphysics/bullet3
- Drake: https://github.com/RobotLocomotion/drake
- Genesis: https://github.com/Genesis-Embodied-AI/Genesis
- Newton: https://github.com/newton-physics/newton
- LeRobot: https://github.com/huggingface/lerobot
- robomimic: https://github.com/ARISE-Initiative/robomimic
- ManiSkill: https://github.com/haosulab/ManiSkill
- Gymnasium Robotics: https://github.com/Farama-Foundation/Gymnasium-Robotics

### Foundational robotics architecture documents
- [Simulator and middleware catalog](../AI-Robotics/ROBOTICS-SIMULATOR-AND-MIDDLEWARE-CATALOG.md)
- [Humanoid simulation and digital-twin architecture](../AI-Robotics/HUMANOID-SIMULATION-AND-DIGITAL-TWIN-ARCHITECTURE.md)
- [ROS 2 control and hardware integration playbook](../AI-Robotics/ROS2-CONTROL-AND-HARDWARE-INTEGRATION-PLAYBOOK.md)
- [Robot learning and locomotion R&D](../AI-Robotics/ROBOT-LEARNING-AND-LOCOMOTION-RD.md)
- [Actuator, sensor and power-system modeling](../AI-Robotics/ACTUATOR-SENSOR-AND-POWER-SYSTEM-MODELING.md)
- [Simulation benchmark and validation plan](../Research-and-Science/ROBOTICS-SIMULATION-BENCHMARK-AND-VALIDATION-PLAN.md)

### Additional reusable engineering templates
- [Robotics simulation and middleware catalog](../AI-Robotics/ROBOTICS-SIMULATION-AND-MIDDLEWARE-CATALOG.md)
- [Humanoid digital twin and URDF/MJCF template](../AI-Robotics/HUMANOID-DIGITAL-TWIN-AND-URDF-MJCF-TEMPLATE.md)
- [Robot learning and locomotion pipeline](../AI-Robotics/ROBOT-LEARNING-AND-LOCOMOTION-PIPELINE.md)
- [Hardware-in-the-loop and safety validation](../AI-Robotics/HARDWARE-IN-THE-LOOP-AND-SAFETY-VALIDATION.md)
- [CAD, actuation and sensor engineering](../AI-Robotics/ROBOTICS-CAD-ACTUATION-AND-SENSOR-ENGINEERING.md)
- [Simulation benchmark and reproducibility](../Research-and-Science/ROBOTICS-SIMULATION-BENCHMARK-AND-REPRODUCIBILITY.md)
- [Research pass 12](ROBOTICS-SIMULATION-ENGINEERING-PASS-12.md)

Candidate links are not imported source trees. Check code, dependencies, robot assets, model weights and datasets independently before redistribution or commercial use.
