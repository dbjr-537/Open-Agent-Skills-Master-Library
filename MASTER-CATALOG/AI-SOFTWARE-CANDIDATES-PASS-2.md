# AI Software Candidate Intake — Research Pass 2

**Status:** Candidate discovery and cataloguing only. None of the projects below has been imported by this document. Verify default branch, current release, license, security posture, dependency chain and hardware requirements before import or execution.

## GitHub candidates

| Project | Upstream | Area | Intake status |
|---|---|---|---|
| Hermes Agent | https://github.com/NousResearch/hermes-agent | Personal agent, tools, memory and workflows | Catalogued; verify current license and release |
| Awesome LLM Apps | https://github.com/Shubhamsaboo/awesome-llm-apps | Agent, RAG and LLM application examples | Catalogued; verify each subproject separately |
| vLLM | https://github.com/vllm-project/vllm | High-throughput LLM serving | Catalogued; verify license and accelerator support |
| Ollama | https://github.com/ollama/ollama | Local model runtime | Catalogued; verify license and supported platforms |
| LocalAI | https://github.com/mudler/LocalAI | Self-hosted inference and API compatibility | Catalogued; verify model/runtime support |
| LangGraph | https://github.com/langchain-ai/langgraph | Stateful agent orchestration | Catalogued; verify license and dependencies |
| CrewAI | https://github.com/crewAIInc/crewAI | Multi-agent orchestration | Catalogued; verify license and dependencies |
| Continue | https://github.com/continuedev/continue | Coding assistant and IDE integration | Catalogued; verify license and provider support |
| Goose | https://github.com/block/goose | Open-source AI agent | Catalogued; verify license and tool permissions |
| AutoGPT | https://github.com/Significant-Gravitas/AutoGPT | Autonomous agent platform | Catalogued; inspect current project status and license |

## GitLab candidates and discovery pages

| Project or discovery page | Upstream | Area | Intake status |
|---|---|---|---|
| JessieCLI | https://gitlab.com/explore/projects/topics/local-llm | CLI agent; GitLab topic page reports AGPL-3.0 | Discovery lead; canonical project URL not independently verified |
| stepmold | https://gitlab.com/explore/projects/topics/local-llm | Local LLM multi-step agent reliability | Discovery lead; canonical project URL not independently verified |
| Yana-AI-project | https://gitlab.com/explore/projects/topics/agentic-ai | Local-first agent runtime and governance | Discovery lead; canonical project URL not independently verified |
| agents-govern-framework | https://gitlab.com/explore/projects/topics/human-in-the-loop | Human approval gates, audit trail and agent governance | Discovery lead; topic page describes CC BY-SA 4.0 framework content and MIT tooling; resolve canonical project URL and verify terms |
| GitLab local-llm topic | https://gitlab.com/explore/projects/topics/local-llm | Discovery index | Search source; not an import |
| GitLab agentic-ai topic | https://gitlab.com/explore/projects/topics/agentic-ai | Discovery index | Search source; not an import |

## Bitbucket

No individual Bitbucket AI repository is recorded as verified in this pass. Continue discovery using public repository search for local LLM, agent framework, Python AI, RAG, model serving, computer vision and workflow automation. Record canonical repository URLs only after confirming the repository exists and is public. Do not infer availability from a search snippet.

## Model and dataset intake requirements

For every Hugging Face model or dataset, record:
- Model/dataset identifier and immutable revision or commit.
- Model card or dataset card, intended use, limitations and provenance.
- Exact license identifier and linked terms; commercial use and redistribution separately.
- Training datasets and upstream/base model references when disclosed.
- Weight format, architecture, parameter count, context length and supported inference runtimes where documented.
- Hardware needs, quantization formats, evaluation results and known failure modes.
- Safety, privacy, security and supply-chain notes.

Model cards should be checked for intended use, limitations, training data, evaluation results and license metadata. Prefer safer weight serialization such as Safetensors where supported; do not execute pickle-based artifacts from untrusted sources.

## Research references
- Hugging Face Hub: https://huggingface.co/docs/hub/
- Model cards: https://huggingface.co/docs/hub/model-cards
- Model release checklist: https://huggingface.co/docs/hub/model-release-checklist
- Open-model transparency overview: https://huggingface.co/open-model

## Next actions
1. Resolve canonical project URLs and inspect README, LICENSE, NOTICE, release and dependency files.
2. Verify project maintenance and security advisories.
3. Separate code license from model-weight, dataset and documentation terms.
4. Import only rights-cleared projects into individual source folders with source metadata.
5. Leave unclear or restrictive sources as catalog records with upstream links.
