# Nanotechnology, Superconductivity, AI Materials Discovery & Robotics Simulation — Research Pass 10

**Research date:** 2026-12-09  
**Status:** catalog and preliminary rights screening. No third-party source trees, model weights, datasets, robot assets, or binaries imported.

## A. Nanotechnology and atomistic simulation foundations

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| Atomic Simulation Environment (ASE) | https://gitlab.com/ase/ase | Python toolkit for setting up, running, visualizing and analyzing atomistic simulations; calculator interfaces to DFT and molecular dynamics engines | GNU LGPL, confirmed by official documentation. Review calculator and external-code licenses separately. |
| GPAW | https://gitlab.com/gpaw/gpaw | Density-functional theory using projector-augmented waves; plane-wave, real-space grid and atom-centered basis approaches | GPL-3.0-or-later, as documented by CSC. |
| SchNetPack | https://github.com/atomistic-machine-learning/schnetpack | Deep learning for atomistic systems, molecular properties and machine-learned interatomic potentials | Root copyright/license file fetched; inspect full terms and dependencies before redistribution. |
| atomman | https://github.com/usnistgov/atomman | Atomic-scale modeling tools, defect structures, interatomic potentials and simulation workflows | Candidate; GitHub README/license fetch was inconclusive. Metadata-only until upstream license is checked. |
| pyiron_atomistics | https://github.com/pyiron/pyiron_atomistics | Atomistic simulation workflows and interfaces for materials modeling | Root BSD-3-Clause LICENSE fetched. |
| OpenKIM | https://openkim.org/ | Repository and infrastructure for interatomic models and verification tests | Treat each interatomic model's license and scientific scope separately from the OpenKIM software/API. |
| MatGL | Research paper: https://www.nature.com/articles/s41524-025-01742-y | Materials graph deep-learning models and machine-learned interatomic potentials | Research lead; canonical upstream repository and current license still require direct confirmation. |

## B. AI for materials discovery and catalysis

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| FAIR-Chem | https://github.com/facebookresearch/fairchem | AI models and tools for atomistic simulation and materials discovery, including catalysis research | Candidate; code, checkpoints, datasets and benchmark terms must be checked independently. |
| SchNetPack | https://github.com/atomistic-machine-learning/schnetpack | Atomistic machine learning, molecular property prediction and potential learning | Root copyright file fetched; full license terms and model/data provenance need review. |
| Open Catalyst Project | https://opencatalystproject.org/ | Research datasets and benchmarks for machine-learning-driven catalyst discovery | Dataset terms, source code, checkpoints and benchmark use are separate rights records. |
| MACE | https://github.com/ACEsuit/mace | Equivariant machine-learning interatomic potentials | Candidate; verify current license, pretrained model terms and training data before import. |
| NequIP | https://github.com/mir-group/nequip | E(3)-equivariant neural network interatomic potentials | Candidate; verify license and model/dataset provenance. |

## C. Superconductivity, quantum transport and spintronics

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| Kwant | https://gitlab.kwant-project.org/kwant/kwant | Tight-binding quantum transport; conductance, scattering, wavefunctions and Green's functions; supports superconductivity, spintronics, graphene and topological systems | Open-source project. GitHub repository is a mirror; use GitLab upstream and inspect LICENSE.rst before import. |
| Quantum ESPRESSO | https://github.com/QEF/q-e | First-principles electronic-structure calculations and materials simulations | Candidate from Pass 9; verify exact current license and package components. |
| GPAW | https://gitlab.com/gpaw/gpaw | DFT and electronic structure for materials and nanoscale systems | GPL-3.0-or-later. |
| OpenMX | https://www.openmx-square.org/ | First-principles electronic-structure calculations, including non-collinear magnetism and transport | Source availability and redistribution terms require direct review. |
| Wannier90 | https://github.com/wannier-developers/wannier90 | Maximally localized Wannier functions for electronic structure and materials analysis | Candidate; verify current license and bundled components. |
| PythTB | https://github.com/pythtb/pythtb | Tight-binding models and topological band-structure calculations | Candidate; verify exact license and current upstream. |

**Scope note:** Kwant supports superconducting quantum-transport models; it is not a general-purpose material-discovery engine and does not replace experimental critical-temperature, current-density, or material-stability measurements.

## D. Robotics simulation, control and reusable robot assets

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| MuJoCo | https://github.com/google-deepmind/mujoco | Physics engine for robotics, contact dynamics, articulated systems and control research | Apache-2.0, recorded in earlier pass. |
| MuJoCo Menagerie | https://github.com/google-deepmind/mujoco_menagerie | Curated robot models and assets for MuJoCo | Per-model licensing applies. Individual robot directories have separate license notices; do not bulk redistribute under one assumed license. |
| Bullet Physics | https://github.com/bulletphysics/bullet3 | Real-time collision detection and rigid-body/multibody dynamics; includes PyBullet bindings | Root LICENSE not confirmed in this check; metadata-only until exact terms are inspected. |
| ROS 2 | https://github.com/ros2/ros2 | Robot middleware, tools and software libraries for robot application development | Meta-project; packages have their own licenses. Track each package and dependency individually. |
| ROS 2 grid_map | https://github.com/ANYbotics/grid_map | Layered 2D grid maps for mobile robotics, terrain, elevation and foothold-related data | Root BSD-style license fetched; preserve full notice. |
| Isaac Lab | https://github.com/NVIDIA-Omniverse/IsaacLab | Robot learning and simulation workflows built around NVIDIA Isaac Sim | Candidate; inspect current license, simulator dependencies, asset terms and platform requirements. Do not assume all required components are open source. |

## E. Data, model and scientific validation policy

1. Model weights are separate assets. Record checkpoint license, download source, intended use, training-data provenance, checksum and restrictions separately from code.
2. Atomistic models need domain validation. Record element coverage, chemical systems, temperature/pressure range, phase coverage, training-data lineage and known failure modes.
3. Superconductivity claims require experimental evidence. Simulated band structures, density of states, pairing models or transport signatures are not proof of a new superconductor or usable device.
4. Robot models need asset-level rights checks. URDF/MJCF files, meshes, textures, CAD exports, calibration files and vendor assets may have different licenses.
5. Simulation is not safety certification. Robot collision, stability, contact, actuator and control simulations must be followed by hardware validation and risk assessment before real-world deployment.
6. Preserve source commits, release tags, environment lockfiles, solver versions, benchmark provenance, citations and license notices.
7. Do not copy source trees, datasets, weights or assets until exact upstream and third-party terms have been reviewed.

## Research references

- ASE official documentation and licensing: https://docs.ase-lib.org/
- GPAW documentation and license: https://gpaw.readthedocs.io/ ; https://docs.csc.fi/apps/gpaw/
- Kwant documentation: https://www.kwant-project.org/doc/dev/pre/about
- Kwant upstream GitLab: https://gitlab.kwant-project.org/kwant/kwant
- Kwant GitHub mirror: https://github.com/kwant-project/kwant
- ASE calculator ecosystem overview: https://www.scm.com/doc/ASE/calculators.html
- MatGL research paper: https://www.nature.com/articles/s41524-025-01742-y
- Open Catalyst Project: https://opencatalystproject.org/
- MuJoCo Menagerie per-asset licensing: https://github.com/google-deepmind/mujoco_menagerie
