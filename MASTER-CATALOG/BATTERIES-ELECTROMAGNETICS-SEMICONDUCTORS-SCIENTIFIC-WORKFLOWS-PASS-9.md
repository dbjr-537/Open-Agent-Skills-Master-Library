# Batteries, Electromagnetics, Semiconductor TCAD & Scientific Materials Workflows — Research Pass 9

**Research date:** 2026-12-09  
**Status:** catalog and preliminary rights screening. No third-party source trees, model weights, datasets, or binaries imported.

## A. Battery modeling, electrochemistry and energy systems

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| PyBaMM | https://github.com/pybamm-team/PyBaMM | Python framework for physics-based battery models, differential-equation solvers, parameter sets, experiment simulation and visualization | BSD-3-Clause, confirmed in upstream README and documentation. Preserve notices and cite relevant methods. |
| Cantera | https://github.com/Cantera/cantera | Chemical kinetics, thermodynamics, transport and reacting-flow calculations; useful for combustion, electrochemistry and energy modeling | Candidate; verify exact license and dependencies before import. |
| OpenModelica | https://github.com/OpenModelica/OpenModelica | Modelica-based equation-oriented modeling and simulation for multi-domain physical systems | Candidate; verify license and bundled components. |
| MOOSE Framework | https://github.com/idaholab/moose | Multiphysics finite-element framework used in energy, materials and nuclear engineering research | Candidate; review current license, modules and dependency notices. |
| OpenFOAM | https://github.com/OpenFOAM/OpenFOAM-dev | Computational fluid dynamics and multiphysics engineering workflows | Candidate; distributions and vendor variants can have different packaging and terms. Verify the selected upstream tree. |

## B. Electromagnetics, magnetic materials and multiphysics

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| Elmer FEM | https://github.com/ElmerCSC/elmerfem | Finite-element multiphysics: electromagnetics, structural mechanics, heat transfer and fluid dynamics | OSRI catalog reports GPL-2.0 with some LGPL libraries. Confirm each component's notice and license before redistribution. |
| openEMS | https://github.com/thliebig/openEMS | FDTD electromagnetic simulation, including electric and magnetic field behavior | GPL-3.0, previously screened. Geometry, meshing, excitations, boundary conditions and convergence must be validated. |
| Meep | https://github.com/NanoComp/meep | FDTD electromagnetics in 1D/2D/3D and cylindrical coordinates; supports dispersive and anisotropic electric and magnetic materials | GNU GPL family; confirm exact version in the selected source revision. |
| DEVSIM | https://github.com/devsim/devsim | Semiconductor TCAD using finite-volume PDE methods; DC, AC, transient and custom equations in 1D/2D/3D | Root Apache-2.0 LICENSE fetched. |
| GetDP | https://gitlab.onelab.info/getdp/getdp | General finite-element solver for electromagnetic and other field problems | Candidate; verify license and version. |
| FEMM | https://www.femm.info/wiki/HomePage | 2D planar and axisymmetric low-frequency electromagnetic, electrostatic and heat-flow analysis | Source and distribution terms require separate verification; do not assume permissive licensing. |

## C. Semiconductor and nanoelectronic device research

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| DEVSIM | https://github.com/devsim/devsim | Research TCAD device simulator with user-defined equations and Python scripting | Apache-2.0 LICENSE fetched. |
| Sesame | https://github.com/usnistgov/sesame | Open-source simulator for semiconductor devices, especially drift-diffusion and optoelectronic device research | Candidate; verify current license and model assumptions. |
| nextnano (reference only) | https://www.nextnano.com/ | Commercial semiconductor and nanostructure simulation software | Not classified as open source; keep out of the open-source import queue. |
| Quantum ESPRESSO | https://github.com/QEF/q-e | First-principles electronic-structure and materials simulation | Candidate; correct upstream repository and license must be independently checked before import. |
| GPAW | https://gitlab.com/gpaw/gpaw | Density-functional theory and atomistic simulations | Candidate; verify current license and dependencies. |

## D. Materials data interoperability and workflow orchestration

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| OPTIMADE specification | https://github.com/Materials-Consortia/OPTIMADE | Common REST API specification for interoperable materials databases | Root license is CC BY 4.0 for the specification repository. Treat specification rights separately from server implementations and database contents. |
| MISPR | https://github.com/molmd/mispr | Automated materials-science workflows integrating DFT and molecular dynamics, with workflow chaining and result storage | Candidate; inspect exact upstream license and dependency notices. |
| atomate2 | https://github.com/materialsproject/atomate2 | Reusable computational materials workflows | Candidate from Pass 8; exact redistribution rights and dependency notices need a complete review. |
| AiiDA | https://github.com/aiidateam/aiida-core | Provenance-aware automation and workflow engine for computational science | Candidate; verify license and plugins separately. |
| FireWorks | https://github.com/materialsproject/fireworks | Workflow management and execution for scientific calculations | Candidate; verify license and maintenance status before import. |

## E. Molecular and particle simulation

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| LAMMPS | https://github.com/lammps/lammps | Large-scale molecular dynamics for metals, semiconductors, polymers, biomolecules and granular systems | GPL-2.0; verify package-specific components. |
| FEASST | https://github.com/usnistgov/feasst | NIST Free Energy and Advanced Sampling Simulation Toolkit; Monte Carlo particle and molecular simulations | NIST-hosted project; retrieve and review repository license before any source import. |
| OpenMM | https://github.com/openmm/openmm | Molecular dynamics for biomolecular simulation | Mixed MIT/LGPL components were noted in earlier screening; preserve all component notices. |
| HOOMD-blue | https://github.com/glotzerlab/hoomd-blue | GPU-accelerated particle and molecular dynamics | Candidate; verify exact license and optional dependency terms. |

## F. Research and engineering quality controls

- **Magnetics:** distinguish static, quasi-static, low-frequency and full-wave electromagnetic models. A field solver's output depends on geometry, mesh, constitutive laws, excitation, boundary conditions and convergence.
- **Battery models:** record chemistry, cell format, parameter source, temperature, aging assumptions, operating profile and validation dataset. A parameter set for one cell is not universal.
- **Semiconductors:** document material parameters, doping, contact models, mesh convergence, transport assumptions and calibration data. Research TCAD is not automatically a substitute for industrial process/device sign-off.
- **Materials data:** API access does not imply unrestricted bulk redistribution. Track database terms, attribution, rate limits, provenance and dataset versions separately from client code.
- **Scientific reproducibility:** pin source commits, solver versions, mesh files, parameter sets, input decks, environment manifests, random seeds and validation outputs.
- **Safety boundary:** simulation is a modeling aid, not experimental verification or a guarantee of device, battery, biological or structural safety.

## Research references

- PyBaMM official repository and documentation: https://github.com/pybamm-team/PyBaMM ; https://docs.pybamm.org/
- Elmer FEM official repository: https://github.com/ElmerCSC/elmerfem
- DEVSIM official repository and documentation: https://github.com/devsim/devsim ; https://devsim.org/
- OPTIMADE specification: https://github.com/Materials-Consortia/OPTIMADE
- NIST FEASST documentation: https://pages.nist.gov/feasst/
- LAMMPS official project: https://www.lammps.org/
- OSRI simulation catalog: https://open-source-research-initiative.github.io/simulation-lab/
