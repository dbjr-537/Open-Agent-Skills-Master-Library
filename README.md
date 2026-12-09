# Open Agent Skills Master Library

A source-preserving master library of open AI agent skills, workflows, tools, and related resources.

**Repository:** https://github.com/dbjr-537/Open-Agent-Skills-Master-Library

## Mission
Collect and organize reusable agent skills, agent workflows, MCP servers, prompt libraries, automation components, research tools, and developer resources from public ecosystems. Upstream projects remain separated by source and repository name. The intake sequence is discovery and cataloguing, rights-aware bulk import, then quality review and deduplication.

## Expanded multidisciplinary library
The library includes a cross-domain taxonomy and research-source directory covering AI/software, Earth science, chemistry and materials, botany and herbal evidence, psychology and nonverbal communication, law, business, religion, philosophy, mathematics, engineering, and space/aerospace.
- [Domain taxonomy](MASTER-CATALOG/DOMAIN-TAXONOMY.md)
- [Multidisciplinary research source directory](MASTER-CATALOG/MULTIDISCIPLINARY-SOURCE-DIRECTORY.md)
These documents are discovery starting points; they do not imply third-party repositories or datasets have been imported.

## Repository layout
- `GitHub/`, `GitLab/`, `Bitbucket/`, `HuggingFace/`, `Other-Sources/` — source-specific repository collections; each upstream project gets its own folder.
- `Skills/`, `AI-Agents/`, `Agent-Workflows/`, `Automation/`, `MCP-Servers/`, `Prompt-Libraries/`, `Developer-Tools/`, `Research-and-Science/`, `Business-and-Productivity/` — topical indexes and original local work.
- `MASTER-CATALOG/` — source register, import log, taxonomy and review queue.

## Current status
The repository contains original catalogs, engineering documents and templates. Candidate sources listed in the register are not considered imported unless the import log explicitly records successful import. See [source register](MASTER-CATALOG/SOURCE-REGISTER.md) and [import log](MASTER-CATALOG/IMPORT-LOG.md).

## Import and licensing rules
Public visibility does not automatically grant redistribution rights. Preserve original licenses and notices; import full source trees only when the license or permission allows it. For unclear or unlicensed sources, retain metadata and upstream links rather than copying source files.

## Source-folder convention
`<Platform>/<Owner>--<RepositoryName>/`
Each imported source folder should retain upstream structure and include `SOURCE-METADATA.md` recording upstream URL, source revision, import date, license and local changes.

## AI automation and engineering
- [Master index](MASTER-CATALOG/AI-AUTOMATION-LIBRARY-INDEX.md)
- [Local AI model runtime guide](AI-Models/LOCAL-MODEL-RUNTIME-GUIDE.md)
- [Agent skill development template](Skills/SKILL-DEVELOPMENT-TEMPLATE.md)
- [Agent design template](AI-Agents/AGENT-DESIGN-TEMPLATE.md)
- [Agent pipeline R&D template](Agent-Workflows/PIPELINE-RD-TEMPLATE.md)
- [Document OCR workflow template](Automation/Templates/DOCUMENT-OCR-WORKFLOW.md)
- [Skill ingestion pipeline](AI-Agents/SKILL-INGESTION-AND-CATALOG-PIPELINE.md)
- [AI skill evaluation framework](Research-and-Science/AI-SKILL-EVALUATION/README.md)
- [Agentic RAG workflow](Automation/Templates/AGENTIC-RAG-WORKFLOW.md)
- [OCR benchmark and test plan](Research-and-Science/Document-Processing-OCR/BENCHMARK-AND-TEST-PLAN.md)

## 3D AI, modeling, CAD and animation
- [Generative 3D model catalog](AI-3D/GENERATIVE-3D-MODEL-CATALOG.md)
- [3D reconstruction, mesh and geometry toolkit](AI-3D/3D-RECONSTRUCTION-MESH-AND-GEOMETRY-TOOLKIT.md)
- [CAD and procedural modeling catalog](AI-3D/CAD-PROCEDURAL-MODELING-AND-ENGINEERING-CATALOG.md)
- [Rigging, motion capture and character animation catalog](AI-3D/RIGGING-MOTION-CAPTURE-AND-CHARACTER-ANIMATION-CATALOG.md)
- [Local 3D asset production pipeline](AI-3D/LOCAL-3D-ASSET-PRODUCTION-PIPELINE.md)
- [3D dataset provenance and evaluation](Research-and-Science/3D-MODEL-DATASET-PROVENANCE-AND-EVALUATION.md)

This expansion adds original catalogs and templates only. Upstream source trees, checkpoints, datasets and 3D assets have not been copied in this pass.
