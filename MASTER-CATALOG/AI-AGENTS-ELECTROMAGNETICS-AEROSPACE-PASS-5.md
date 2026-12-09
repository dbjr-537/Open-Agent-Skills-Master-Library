# AI Agent Frameworks, Electromagnetics & Aerospace Simulation — Research Pass 5

**Research date:** 2026-12-09  
**Status:** Candidate repositories and software documented. No third-party source trees imported. Repository search results are discovery evidence only; verify canonical upstream, current license, release activity, dependencies and security before copying or deploying.

## 1. AI agent frameworks and coding agents

The ecosystem directory below is a discovery map, not an endorsement or a statement that every listed component is fully open source. Framework core, hosted control plane, integrations, model access and optional enterprise modules may have different terms.

| Project | Canonical upstream | Main use | Intake status |
|---|---|---|---|
| Google Agent Development Kit (ADK) | https://github.com/google/adk-python | Python toolkit for building, orchestrating, evaluating and deploying agents | Candidate; verify current license and dependencies |
| VoltAgent | https://github.com/VoltAgent/voltagent | TypeScript AI agent framework and observability | Candidate; verify current license and optional services |
| TEN Framework | https://github.com/TEN-framework/ten-framework | Real-time multimodal voice and conversational agent framework | Candidate; verify component licenses and runtime dependencies |
| Open SWE | https://github.com/langchain-ai/open-swe | Asynchronous software engineering agent workflow | Candidate; inspect deployment, sandbox and cloud dependencies |
| LangGraph | https://github.com/langchain-ai/langgraph | Stateful, graph-based agent orchestration and durable workflows | Previously catalogued in Pass 2; reassess current license/version |
| CrewAI | https://github.com/crewAIInc/crewAI | Role/task-oriented multi-agent orchestration | Previously catalogued in Pass 2; reassess current license/version |
| OpenHands | https://github.com/All-Hands-AI/OpenHands | Software development agent and agent SDK | Candidate; inspect runtime/sandbox architecture |
| Qwen Code | https://github.com/QwenLM/qwen-code | Terminal-based coding agent with model/tool integrations | Candidate; verify license and supported model endpoints |
| Goose | https://github.com/block/goose | Extensible local coding agent with tool integrations | Previously catalogued in Pass 2; reassess current license/version |
| smolagents | https://github.com/huggingface/smolagents | Lightweight Python agent framework | Candidate; check release activity and tool-execution boundaries |

Useful discovery directories:
- https://github.com/awesome-llms-labs/awesome-ai-agents
- https://github.com/aloth/awesome-ai-agents
- https://github.com/kaushikb11/awesome-llm-agents

These directories are indexes. Preserve their attribution and do not treat their inclusion as proof of quality or license compatibility. Dynamic agent ecosystem listings change rapidly; record the date checked and the exact upstream commit.

## 2. Electromagnetics and magnetic component simulation

| Project | Canonical upstream | Main capability | License / import notes |
|---|---|---|---|
| Meep | https://github.com/NanoComp/meep | FDTD electromagnetic simulation in 1D/2D/3D/cylindrical coordinates; Python, Scheme and C++ APIs; MPI support; dispersive and nonlinear materials | GPL; retain license and notices, evaluate copyleft obligations before redistribution |
| openEMS | https://github.com/thliebig/openEMS | Open EC-FDTD electromagnetic solver; antenna, RF and field simulations | GPL-3.0 according to current project information; confirm upstream LICENSE and bundled dependency licenses |
| CSXCAD | https://github.com/thliebig/CSXCAD | Geometry and material description used with openEMS | Check exact license and compatibility with openEMS version |
| OpenMagnetics | https://openmagnetics.com/ | Magnetic component design and simulation: cores, windings, losses, thermal behavior, parasitics and converter topologies | Official website discovered; canonical repository/license not confirmed in this pass. Do not import until verified |

### Electromagnetics library taxonomy

- Maxwell equations and analytical field solutions
- Finite-difference time-domain (FDTD)
- Finite-element methods (FEM) and boundary-element methods
- Magnetostatic and magnetodynamic analysis
- RF, antennas, waveguides and microwave engineering
- Magnetic core and winding design
- Inductors, transformers, motors and generators
- Eddy currents, hysteresis and core losses
- Magneto-optics, gyrotropic materials and dispersive media
- Mesh generation, boundary conditions, convergence and validation
- Measurement data, calibration and uncertainty

Meep is particularly relevant for wave propagation and material electromagnetic response. It is not a general-purpose magnetic-circuit designer. openEMS is useful for full-wave RF/antenna/EMC work. OpenMagnetics appears more directly focused on magnetic components; verify its source repository and license before adding a source tree.

## 3. Aerospace, rocket and spacecraft simulation

| Project | Upstream | Main capability | Assessment |
|---|---|---|---|
| RocketPy | https://github.com/RocketPy-Team/RocketPy | Python rocket flight simulation with atmosphere, wind, vehicle, motor and trajectory models | Strong candidate for educational/research flight dynamics; inspect current license, validation, model limits and tests |
| RocketPy paper | https://github.com/RocketPy-Team/RocketPaper | Publication and reproducibility material associated with RocketPy | Related research artifact; keep separate from software source |
| KosmOSS | https://github.com/Kosmos-Industries/KosmOSS | Early-stage Rust spacecraft simulation/control stack with orbital mechanics, attitude dynamics and visualization | Alpha-stage candidate; do not treat as flight-qualified |
| GDX Aerospace | https://github.com/Geopossib/gdxaerospace | Advertised Python aerospace engineering ecosystem covering aerodynamics, propulsion, electric propulsion, flight dynamics, structures and thermal/CFD | Search result only; inspect exact upstream repository, license, test suite and engineering validation before use |
| RocketPy topic discovery | https://github.com/topics/rocket-simulation | Discovery index for related rocket simulation repositories | Search index only; assess each project individually |

Engineering intake requirements:
- Record equations, assumptions, units, valid input ranges and source references.
- Distinguish educational simulation from validated engineering software.
- Capture test coverage, validation cases, model fidelity, numerical integration method and uncertainty.
- Never infer flight readiness from a working simulation or an attractive visualization.
- For propulsion software, document model boundaries and safety assumptions; use qualified review for real hardware.

## 4. Repository intake and risk controls

Before copying any project into the master library:
1. Verify the canonical upstream repository and default branch.
2. Fetch and read LICENSE, NOTICE, COPYING, README, SECURITY and contribution guidance.
3. Record the exact source commit SHA or release tag.
4. Inspect dependencies, install scripts, CI workflows, binaries and post-install hooks.
5. Review open security advisories and maintenance activity.
6. Run tests in an isolated environment before considering execution.
7. Preserve upstream source tree, licenses and notices under a separate folder.
8. Add SOURCE-METADATA.md and an import-log entry.
9. Keep local modifications outside upstream files or in a clearly marked patch/overlay.
10. Do not import proprietary submodules, credentials, restricted data or generated artifacts with unclear rights.

## 5. Priority order for deeper verification

1. Meep — mature scientific FDTD project; verify version/license/dependencies and add reproducible examples.
2. RocketPy — inspect documentation, test suite, validation cases and license.
3. openEMS + CSXCAD — verify exact license compatibility and build requirements.
4. Google ADK, VoltAgent and TEN Framework — compare agent architecture, tool execution, memory, deployment and telemetry.
5. Open SWE, OpenHands, Goose and Qwen Code — evaluate sandbox isolation, filesystem permissions, secrets handling and approval gates before execution.
6. OpenMagnetics and GDX Aerospace — verify canonical repositories, project maturity, test suites and source licensing.

## 6. Status

- Research pass 5 candidate directory created.
- No third-party source trees copied.
- No external code executed.
- Licenses and current release status remain subject to per-repository verification.


## 7. License and upstream verification notes — December 9, 2026

This section records a deeper spot-check of selected upstream files. It does not replace a full dependency and security review.

| Project | Verified evidence | Practical conclusion |
|---|---|---|
| Google ADK Python | Upstream repository identifies Apache-2.0 and describes code-first agent building, evaluation, deployment, workflow runtime and tool confirmation | Strong candidate for the agent framework comparison set. Preserve Apache license and notices; check each dependency and optional Google service separately. |
| VoltAgent | Upstream repository contains a MIT license file and describes an open-source TypeScript framework with tools, MCP, memory, RAG, workflows and guardrails; it distinguishes the framework from VoltOps hosted/self-hosted platform components | Candidate for source review. Do not assume every VoltOps feature or managed service is part of the MIT-licensed framework. |
| TEN Framework | Its root license text starts from Apache-2.0 but adds conditions limiting end-user-device hosting and deployment that competes with Agora or enables third parties to compete; it also imposes restrictions on deployment purpose | **Do not label it an unrestricted Apache-2.0 project or assume OSI-approved open source.** Treat it as source-available with additional commercial/use restrictions until legal review confirms suitability. |
| openEMS | Upstream README identifies GPLv3; repository provides COPYING. README documents FDTD, scripting interfaces, build dependencies and smoke/unit tests | License is verified at repository level. If redistributing modifications or combined derivative works, assess GPLv3 obligations. Preserve COPYING and notices. |
| RocketPy | Upstream repository's LICENSE file is MIT. README includes documentation, package distribution, code coverage and contributor references | License verified at repository level. Before import, inspect model validation, test suite, version, dependency tree and report limitations. |
| Meep | Upstream README states GNU GPL and describes FDTD simulation with Python/Scheme/C++ interfaces, multidimensional and cylindrical support, MPI parallelism and CI workflows | GPL family confirmed by README; exact GPL version and root license file should be checked from the pinned source revision before copying. |

### Important correction to candidate classification

TEN Framework must remain a restricted-license review item, not grouped with permissively licensed frameworks. A license that includes additional commercial or deployment limitations may not meet the library's definition of open-source software even if its marketing describes it as open source. Store the complete license text and a plain-language restriction note with any future catalog entry.

### Source evidence links

- Google ADK: https://github.com/google/adk-python and https://github.com/google/adk-python/blob/main/LICENSE
- VoltAgent: https://github.com/VoltAgent/voltagent and https://github.com/VoltAgent/voltagent/blob/main/LICENCE
- TEN Framework: https://github.com/TEN-framework/ten-framework and https://github.com/TEN-framework/ten-framework/blob/main/LICENSE
- openEMS: https://github.com/thliebig/openEMS and https://github.com/thliebig/openEMS/blob/master/COPYING
- RocketPy: https://github.com/RocketPy-Team/RocketPy and https://github.com/RocketPy-Team/RocketPy/blob/master/LICENSE
- Meep: https://github.com/NanoComp/meep

