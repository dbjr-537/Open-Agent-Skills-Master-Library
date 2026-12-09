# Biomedical AI, Neuroscience, Quantum Computing & Robotics — Research Pass 7

**Research date:** 2026-12-09  
**Status:** source discovery and license spot-checks. No upstream source trees, model weights, datasets, or binaries were imported.

## A. Biomedical and computational-biology AI

| Project | Upstream | Scope | License check / status |
|---|---|---|---|
| Biomni | https://github.com/snap-stanford/Biomni | General-purpose biomedical research AI agent | Root Apache-2.0 LICENSE fetched. Catalogued; inspect data, model, API, and tool dependencies separately. |
| ToolUniverse | https://github.com/mims-harvard/ToolUniverse | Tool ecosystem for AI scientists, with scientific tools and MCP integration | Root Apache-2.0 LICENSE fetched. Catalogued; inspect each integrated external service/tool's own terms. |
| OpenBioMed | https://github.com/ OpenBioMed / OpenBioMed | Biomedical AI platform lead | Exact canonical repository path and license require confirmation; discovery lead only. |
| ClawBio | https://github.com/ClawBio/ClawBio | Bioinformatics agent skills lead | Canonical upstream identity and current license need direct confirmation; discovery lead only. |
| BRAD | https://github.com/ brad / BRAD | Biomedical research assistant lead | Exact canonical repository path requires confirmation; discovery lead only. |

Curated landscape reference: https://github.com/TaufiaHussain/open-source-computational-biology-agents  
Treat this as a discovery index, not as proof that each linked project is maintained, safe, or scientifically validated. Its own README warns that public code does not establish biological correctness, reproducibility, clinical suitability, or safe autonomous operation.

## B. Laboratory automation and experimental systems

| Project | Upstream | Scope | License check / status |
|---|---|---|---|
| PyLabRobot | https://github.com/PyLabRobot/pylabrobot | Hardware-agnostic Python control for liquid handlers, plate readers, pumps, scales, and lab automation equipment | Root MIT LICENSE fetched. Catalogued; verify device drivers and hardware-specific safety constraints. |
| Bonsai | https://github.com/bonsai-rx/bonsai | Visual reactive programming for experiment control and real-time data streams | Candidate; exact upstream revision and license need verification. |
| OpenBCI GUI | https://github.com/OpenBCI/OpenBCI_GUI | EEG/EMG/ECG signal acquisition and visualization | Candidate; inspect hardware firmware, data format, and third-party components separately. |

## C. Neuroscience and neural simulation

| Project | Upstream | Scope | License check / status |
|---|---|---|---|
| Brian 2 | https://github.com/brian-team/brian2 | Python simulator for spiking neural networks | Root license fetched: CeCILL 2.1. Catalogued; preserve the complete license and attribution. |
| NEST Simulator | https://github.com/nest/nest-simulator | Large-scale simulation of spiking neuronal networks | Root GPL-2.0 LICENSE fetched. Catalogued; review build dependencies and optional modules. |
| NEURON | https://github.com/neuronsimulator/nrn | Simulation of detailed biological neurons and networks | Candidate; exact current license and version to verify before import. |
| Brain Modeling Toolkit | https://github.com/AllenInstitute/bmtk | Build and simulate brain circuit models with multiple simulator backends | Candidate; inspect upstream license and each backend's terms. |
| Brainstorm | https://github.com/brainstorm-tools/brainstorm3 | EEG, MEG, fNIRS and electrophysiology analysis | Candidate; upstream identifies GPL-3.0; verify current license file and bundled assets. |

## D. Quantum computing and quantum-system simulation

| Project | Upstream | Scope | License check / status |
|---|---|---|---|
| Qiskit | https://github.com/Qiskit/qiskit | SDK for quantum circuit development and quantum-computing workflows | README identifies Apache-2.0; root LICENSE path was not found in this check. Verify exact license file/path and package split before import. |
| Cirq | https://github.com/quantumlib/Cirq | Python framework for quantum circuits, simulators, and quantum hardware workflows | Root Apache-2.0 LICENSE fetched. Catalogued; hardware-provider terms remain separate. |
| PennyLane | https://github.com/PennyLaneAI/pennylane | Quantum machine learning and differentiable quantum programming | Root Apache-2.0 LICENSE fetched. Catalogued; plugin/device packages need separate review. |
| QuTiP | https://github.com/qutip/qutip | Quantum Toolbox in Python for simulating quantum systems | Root LICENSE path not found in this check. Metadata-only until exact license path and release are verified. |

## E. Robotics, dynamics and physical simulation

| Project | Upstream | Scope | License check / status |
|---|---|---|---|
| MuJoCo | https://github.com/google-deepmind/mujoco | Multi-joint dynamics with contact; robotics, biomechanics, control and ML simulation | Root Apache-2.0 LICENSE fetched. Catalogued; model assets and Menagerie assets must be reviewed independently. |
| OpenSim | https://github.com/opensim-org/opensim-core | Musculoskeletal modeling, movement analysis and biomechanics | Candidate; verify current license and data/model asset terms. |
| SOFA | https://github.com/sofa-framework/sofa | Real-time physical simulation, deformable bodies and medical/robotic simulation | Candidate; verify current source license, plugins, and bundled assets. |

## F. Evidence, safety and import controls

1. Distinguish **agent**, **tool platform**, **scientific library**, **simulator**, and **hardware-control layer**. They are not interchangeable.
2. Scientific and biomedical agents can generate plausible but incorrect hypotheses, code, and interpretations. Require traceable sources, reproducible runs, domain-expert review, and independent validation.
3. Never let an AI agent directly command a physical lab instrument, robot, patient-care device, or hazardous process without deterministic interlocks, hardware limits, human authorization, monitoring, and emergency-stop paths.
4. For biomedical data, check privacy, consent, provenance, de-identification, jurisdiction, and data-use agreements. A software license does not grant rights to datasets or patient records.
5. Keep code, model weights, training data, scientific datasets, papers, and hardware/robot assets as separate license and provenance records.
6. Pin tags/commits, retain LICENSE/NOTICE and file-level notices, record dependency manifests, and scan packages before import.
7. Only import full source trees when redistribution is permitted; otherwise retain metadata and upstream links.

## Discovery references

- Computational biology agent landscape: https://github.com/TaufiaHussain/open-source-computational-biology-agents
- Neuroscience and research tools directory: https://gloneuro.org/tools.html
- Biomedical and clinical software catalog: https://machcatalog.org/
- Open-source biomedical computing institute: https://sci.utah.edu/cibc/
- UCSF Biorouter agent marketplace: https://biorouter.ucsf.edu/baam.html

