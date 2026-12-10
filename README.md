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

The public repository is created and the initial source register and catalog files are in place. **Candidate sources listed in the register have not yet been imported.** Import status must reflect actual files present in this repository.

See [MASTER-CATALOG/SOURCE-REGISTER.md](MASTER-CATALOG/SOURCE-REGISTER.md) and [MASTER-CATALOG/IMPORT-LOG.md](MASTER-CATALOG/IMPORT-LOG.md).

## Import and licensing rules

Public visibility does not automatically grant redistribution rights. Preserve original licenses and notices; import full source trees only when the license or permission allows it. For unclear or unlicensed sources, retain metadata and upstream links rather than copying source files.

## Source-folder convention

`<Platform>/<Owner>--<RepositoryName>/`

Each imported source folder should retain the upstream repository's original structure and include a `SOURCE-METADATA.md` recording upstream URL, source revision, import date, license, and local changes. Do not overwrite upstream files with local edits.

## Import log

See [MASTER-CATALOG/IMPORT-LOG.md](MASTER-CATALOG/IMPORT-LOG.md).


## AI automation and engineering library

- [AI Models, Skills, Agents & Automation Master Index](MASTER-CATALOG/AI-AUTOMATION-LIBRARY-INDEX.md)
- [Local AI Model Runtime Guide](AI-Models/LOCAL-MODEL-RUNTIME-GUIDE.md)
- [Agent Skill Development Template](Skills/SKILL-DEVELOPMENT-TEMPLATE.md)
- [Agent Design Template](AI-Agents/AGENT-DESIGN-TEMPLATE.md)
- [Agent Pipeline R&D Template](Agent-Workflows/PIPELINE-RD-TEMPLATE.md)
- [Document OCR Workflow Template](Automation/Templates/DOCUMENT-OCR-WORKFLOW.md)

The new catalog and templates are local documentation and original starter materials. Upstream candidate projects remain catalogued only until rights-aware import is completed and recorded in the import log.


### Research, skill curation and evaluation

- [Skill ingestion and catalog pipeline](AI-Agents/SKILL-INGESTION-AND-CATALOG-PIPELINE.md)
- [AI skill evaluation framework](Research-and-Science/AI-SKILL-EVALUATION/README.md)
- [Agentic RAG workflow template](Automation/Templates/AGENTIC-RAG-WORKFLOW.md)
- [OCR benchmark and test plan](Research-and-Science/Document-Processing-OCR/BENCHMARK-AND-TEST-PLAN.md)


## AI robotics and engineering simulation

- [Robotics simulation and middleware catalog](AI-Robotics/ROBOTICS-SIMULATION-AND-MIDDLEWARE-CATALOG.md)
- [Humanoid digital twin and URDF/MJCF template](AI-Robotics/HUMANOID-DIGITAL-TWIN-AND-URDF-MJCF-TEMPLATE.md)
- [Robot learning and locomotion pipeline](AI-Robotics/ROBOT-LEARNING-AND-LOCOMOTION-PIPELINE.md)
- [Hardware-in-the-loop and safety validation](AI-Robotics/HARDWARE-IN-THE-LOOP-AND-SAFETY-VALIDATION.md)
- [CAD, actuation and sensor engineering](AI-Robotics/ROBOTICS-CAD-ACTUATION-AND-SENSOR-ENGINEERING.md)
- [Simulation benchmark and reproducibility](Research-and-Science/ROBOTICS-SIMULATION-BENCHMARK-AND-REPRODUCIBILITY.md)
- [Research pass 12: robotics simulation and engineering](MASTER-CATALOG/ROBOTICS-SIMULATION-ENGINEERING-PASS-12.md)

Foundational robotics architecture documents are also included:
- [Humanoid simulation and digital-twin architecture](AI-Robotics/HUMANOID-SIMULATION-AND-DIGITAL-TWIN-ARCHITECTURE.md)
- [ROS 2 control and hardware integration playbook](AI-Robotics/ROS2-CONTROL-AND-HARDWARE-INTEGRATION-PLAYBOOK.md)
- [Robot learning and locomotion R&D](AI-Robotics/ROBOT-LEARNING-AND-LOCOMOTION-RD.md)
- [Actuator, sensor and power-system modeling](AI-Robotics/ACTUATOR-SENSOR-AND-POWER-SYSTEM-MODELING.md)
- [Robotics simulator and middleware catalog](AI-Robotics/ROBOTICS-SIMULATOR-AND-MIDDLEWARE-CATALOG.md)
- [Robotics simulation benchmark and validation plan](Research-and-Science/ROBOTICS-SIMULATION-BENCHMARK-AND-VALIDATION-PLAN.md)

The new documents above add reusable model, pipeline, HIL, engineering and reproducibility templates. Upstream simulators, middleware, robot models, firmware, weights, datasets and assets are catalogued only; none were copied in this expansion.
