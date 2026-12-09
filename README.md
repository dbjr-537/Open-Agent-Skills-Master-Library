# Open Agent Skills Master Library

A source-preserving master library of open AI agent skills, workflows, tools, and related resources.

**Repository:** https://github.com/dbjr-537/Open-Agent-Skills-Master-Library

## Mission

Collect and organize reusable agent skills, agent workflows, MCP servers, prompt libraries, automation components, research tools, and developer resources from public ecosystems.

Upstream projects remain separated by source and repository name. The intake sequence is discovery and cataloguing, rights-aware bulk import, then quality review and deduplication.

## Expanded multidisciplinary library

The library now includes a cross-domain taxonomy and a research-source directory covering AI/software, Earth science, chemistry and materials, botany and herbal evidence, psychology and nonverbal communication, law, business, religion, philosophy, mathematics, engineering, and space/aerospace.

- [Domain taxonomy](MASTER-CATALOG/DOMAIN-TAXONOMY.md)
- [Multidisciplinary research source directory](MASTER-CATALOG/MULTIDISCIPLINARY-SOURCE-DIRECTORY.md)

These documents establish the collection structure and discovery starting points; they do not imply that linked third-party repositories or datasets have been imported.

## Repository layout

- `GitHub/`, `GitLab/`, `Bitbucket/`, `HuggingFace/`, `Other-Sources/` — source-specific repository collections; each upstream project gets its own folder.
- `Skills/`, `AI-Agents/`, `Agent-Workflows/`, `Automation/`, `MCP-Servers/`, `Prompt-Libraries/`, `Developer-Tools/`, `Research-and-Science/`, `Business-and-Productivity/` — topical indexes and original local work. Do not merge upstream source trees into these folders.
- `MASTER-CATALOG/` — source register, import log, taxonomy, and review queue.

## Current status

The public repository contains original catalog and engineering documents. **Candidate sources listed in the register have not yet been imported unless the import log explicitly says otherwise.** Import status must reflect actual files present in this repository.

See [MASTER-CATALOG/SOURCE-REGISTER.md](MASTER-CATALOG/SOURCE-REGISTER.md) and [MASTER-CATALOG/IMPORT-LOG.md](MASTER-CATALOG/IMPORT-LOG.md).

## Import and licensing rules

Public visibility does not automatically grant redistribution rights. Preserve original licenses and notices; import full source trees only when the license or permission allows it. For unclear or unlicensed sources, retain metadata and upstream links rather than copying source files.

## Source-folder convention

`<Platform>/<Owner>--<RepositoryName>/`

Each imported source folder should retain the upstream repository's original structure and include a `SOURCE-METADATA.md` recording upstream URL, source revision, import date, license, and local changes. Do not overwrite upstream files with local edits.

## AI automation and engineering library

- [AI Models, Skills, Agents & Automation Master Index](MASTER-CATALOG/AI-AUTOMATION-LIBRARY-INDEX.md)
- [Local AI Model Runtime Guide](AI-Models/LOCAL-MODEL-RUNTIME-GUIDE.md)
- [Agent Skill Development Template](Skills/SKILL-DEVELOPMENT-TEMPLATE.md)
- [Agent Design Template](AI-Agents/AGENT-DESIGN-TEMPLATE.md)
- [Agent Pipeline R&D Template](Agent-Workflows/PIPELINE-RD-TEMPLATE.md)
- [Document OCR Workflow Template](Automation/Templates/DOCUMENT-OCR-WORKFLOW.md)

## Research, skill curation and evaluation

- [Skill ingestion and catalog pipeline](AI-Agents/SKILL-INGESTION-AND-CATALOG-PIPELINE.md)
- [AI skill evaluation framework](Research-and-Science/AI-SKILL-EVALUATION/README.md)
- [Agentic RAG workflow template](Automation/Templates/AGENTIC-RAG-WORKFLOW.md)
- [OCR benchmark and test plan](Research-and-Science/Document-Processing-OCR/BENCHMARK-AND-TEST-PLAN.md)

## AI video creation and production

- [Video generation model catalog](AI-Video/VIDEO-GENERATION-MODEL-CATALOG.md)
- [Video editing and compositing catalog](AI-Video/VIDEO-EDITING-AND-COMPOSITING-CATALOG.md)
- [Animation, lip-sync and motion catalog](AI-Video/ANIMATION-LIPSYNC-AND-MOTION-CATALOG.md)
- [Local video production pipeline template](AI-Video/LOCAL-VIDEO-PRODUCTION-PIPELINE-TEMPLATE.md)
- [Video dataset provenance register](Research-and-Science/VIDEO-DATASET-PROVENANCE.md)
- [Video model evaluation runbook](Research-and-Science/VIDEO-MODEL-EVALUATION-RUNBOOK.md)

The video collection currently consists of original research catalogs and workflow/evaluation templates. Upstream code, model weights, datasets, footage and media assets have not been copied in this expansion.
