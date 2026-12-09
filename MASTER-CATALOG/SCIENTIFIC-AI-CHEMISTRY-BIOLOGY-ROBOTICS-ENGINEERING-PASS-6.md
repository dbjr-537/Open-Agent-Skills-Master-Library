# Scientific AI, Chemistry, Biology, Robotics & Engineering — Research Pass 6

**Research date:** 2026-12-09  
**Status:** discovery and rights-aware intake only. No upstream source trees, models, datasets, or binaries were imported in this pass.

## Scope

This pass extends the library beyond general-purpose agent frameworks into scientific research automation, computational chemistry, molecular simulation, bioinformatics, robotics, CAD/CAE, CFD, finite-element analysis, and materials/physics simulation.

## A. Scientific AI and research automation

| Project | Upstream | Purpose | Evidence / intake status |
|---|---|---|---|
| Agent Laboratory | https://github.com/SamuelSchmidgall/AgentLaboratory | LLM-agent workflow spanning literature review, experiment planning/execution, and research-report writing | README and LICENSE located; MIT source-code license stated. Catalogued; not imported. |
| DeepChem | https://github.com/deepchem/deepchem | ML toolchain for drug discovery, quantum chemistry, materials science, and biology | README and MIT LICENSE fetched. Catalogued; not imported. |
| ChemBench | https://github.com/ FutureHouse / ChemBench | Chemistry reasoning benchmark lead | Repository identity and exact upstream path require confirmation; discovery lead only. Do not import. |

**Scientific reliability boundary:** research agents can draft hypotheses, code, and reports; their outputs are not validated scientific findings. Any generated literature claims, calculations, experimental protocols, and results require source checking, reproducible execution, domain review, and independent validation. External model/API access, model weights, datasets, and service terms are separate from a repository's code license.

## B. Computational chemistry and molecular simulation

| Project | Upstream | Purpose | License / rights note |
|---|---|---|---|
| RDKit | https://github.com/rdkit/rdkit | Cheminformatics and ML utilities; molecular structures, descriptors, fingerprints, database integration | README identifies BSD license; actual license file is named `license.txt`, not root `LICENSE`. Fetch and preserve that exact file before import. |
| OpenMM | https://github.com/openmm/openmm | High-performance molecular dynamics toolkit and library with GPU acceleration | Upstream states multiple licenses apply; most code is MIT or LGPL. Preserve `Licenses.txt` and audit file-level coverage before any redistribution. |
| DeepChem | https://github.com/deepchem/deepchem | ML for molecules, proteins, materials, and biology | Root MIT LICENSE fetched. Dependencies, model artifacts, and datasets need separate review. |
| LAMMPS | https://github.com/lammps/lammps | Molecular dynamics and materials simulation | Official documentation states GPLv2; preserve LICENSE and comply with GPL redistribution obligations. |

## C. Bioinformatics and reproducible research workflows

| Project | Upstream | Purpose | License / rights note |
|---|---|---|---|
| Biopython | https://github.com/biopython/biopython | Python tools for biological computation and sequence/structure analysis | Root license is the Biopython License Agreement; some files are dual-licensed BSD-3-Clause. Do not flatten this to a generic BSD label; preserve file headers and license text. |
| Snakemake | https://github.com/snakemake/snakemake | Reproducible, scalable data-analysis workflows | License file path was not confirmed in this spot-check. Catalogued; no source import until exact license and dependencies are checked. |
| Galaxy | https://github.com/galaxyproject/galaxy | Web platform for accessible, reproducible computational biology workflows | Candidate for next pass; inspect repository and component licenses individually before import. |

## D. Robotics and simulation

| Project | Upstream | Purpose | Intake note |
|---|---|---|---|
| ROS 2 | https://github.com/ros2/ros2 | Robotics middleware ecosystem, tools, libraries, and application packages | The repository is a distribution/meta-repository. Individual packages may carry different licenses; inventory package manifests and licenses before importing. |
| Gazebo Sim | https://github.com/gazebosim/gz-sim | Robot and environment simulation | This is the current Gazebo Sim codebase lead; do not substitute the older gazebo-classic repository. Verify current license, dependencies, and version compatibility. |
| MoveIt 2 | https://github.com/moveit/moveit2 | Motion planning/manipulation framework for ROS 2 | Candidate for next pass; package-level notices and dependencies require inspection. |
| Webots | https://github.com/cyberbotics/webots | Robot simulator | Candidate for next pass; verify current license and bundled assets separately. |

## E. CAD, CAE, CFD and numerical physics

| Project | Upstream | Purpose | License / rights note |
|---|---|---|---|
| FreeCAD | https://github.com/FreeCAD/FreeCAD | Parametric 3D CAD and engineering model authoring | Candidate; verify current root and component licensing, bundled libraries, and asset terms before import. |
| OpenFOAM Foundation | https://github.com/OpenFOAM/OpenFOAM-dev | Computational fluid dynamics | OpenFOAM Foundation states GPL distribution. Distinguish Foundation upstream from other vendor/community forks. |
| FEniCSx / DOLFINx | https://github.com/FEniCS/dolfinx | Finite-element scientific computing | Candidate; inspect exact release license and third-party dependencies. |
| Gmsh | https://github.com/live-clones/gmsh | 3D finite-element mesh generation | Discovery lead only; identify authoritative upstream and current license before cataloguing as verified. |
| ParaView | https://github.com/Kitware/ParaView | Scientific visualization and analysis | Candidate; verify license and bundled third-party components. |

## F. Intake decisions and next checks

1. **Ready for deeper rights review:** DeepChem (MIT), Agent Laboratory (MIT source code), RDKit (BSD license identified, filename `license.txt`), OpenMM (mixed MIT/LGPL coverage), LAMMPS (GPLv2), Biopython (Biopython License Agreement with file-level dual-license exceptions), OpenFOAM Foundation (GPL).
2. **Metadata-only pending exact license inspection:** Snakemake, ROS 2 package set, Gazebo Sim, FreeCAD, FEniCSx/DOLFINx, Galaxy, MoveIt 2, Webots, ParaView.
3. **Do not treat project-code licenses as licenses for scientific datasets, pretrained weights, model services, external APIs, papers, images, or bundled CAD/robot assets.** Track those assets separately.
4. Pin an upstream commit or release tag before import; retain LICENSE/NOTICE/COPYING, file-level copyright headers, dependency manifests, and source metadata.
5. Keep upstream source trees separate under `GitHub/<Owner>--<Repository>/`; do not merge their code into the topical indexes.
6. Add automated security, dependency, reproducibility, test, and scientific-validation checks before any candidate is used in a production workflow.

## Source links

- DeepChem: https://github.com/deepchem/deepchem
- RDKit: https://github.com/rdkit/rdkit
- OpenMM: https://github.com/openmm/openmm
- Biopython: https://github.com/biopython/biopython
- Snakemake: https://github.com/snakemake/snakemake
- ROS 2: https://github.com/ros2/ros2
- Gazebo Sim: https://github.com/gazebosim/gz-sim
- FreeCAD: https://github.com/FreeCAD/FreeCAD
- OpenFOAM Foundation: https://github.com/OpenFOAM/OpenFOAM-dev
- LAMMPS: https://github.com/lammps/lammps
- Agent Laboratory: https://github.com/SamuelSchmidgall/AgentLaboratory

