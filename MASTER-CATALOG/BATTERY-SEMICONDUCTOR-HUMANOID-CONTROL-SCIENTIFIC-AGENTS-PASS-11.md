# Battery Systems, Semiconductor Design, Humanoid Control & Scientific Agents — Research Pass 11

**Research date:** 2026-12-09  
**Status:** catalog and preliminary rights screening. No third-party source trees, model weights, datasets, PDKs, robot assets or binaries imported.

## A. Battery-cell, pack and electrochemical modeling

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| BattMo | https://github.com/BattMoTeam/BattMo | Continuum modeling for electrochemical devices; battery-cell research, with MATLAB, Julia, Python and web interfaces described upstream | GitHub listing identifies GPL-3.0. Verify subproject/package terms and dependencies independently. |
| PyBOP | https://github.com/pybop-team/PyBOP | Bayesian/frequentist parameterization and optimization of battery models; works with PyBaMM and experimental data | BSD-3-Clause LICENSE fetched from upstream. |
| liionpack | https://github.com/pybamm-team/liionpack | Battery-pack simulation built on PyBaMM; models cell networks and pack-level cycling | MIT LICENSE fetched from upstream. |
| PyBaMM | https://github.com/pybamm-team/PyBaMM | Electrochemical and equivalent-circuit battery modeling | Already catalogued in Pass 9; BSD-3-Clause recorded there. |
| Cantera | https://github.com/Cantera/cantera | Chemical kinetics, thermodynamics and transport for chemical and energy-system research | Already catalogued in Pass 6/9; review optional components and dependencies. |

Simulation outputs depend on assumptions, parameters, chemistry, thermal boundary conditions and experimental validation. These tools do not certify battery safety or commercial cell performance.

## B. Semiconductor design, EDA and open process design kits

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| OpenROAD | https://github.com/The-OpenROAD-Project/OpenROAD | RTL-to-GDS digital physical-design engine: floorplanning, placement, clock-tree synthesis, routing and finishing | BSD-3-Clause LICENSE fetched from upstream. |
| OpenROAD-flow-scripts | https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts | Reference RTL-to-GDS flow scripts and platform configuration | Separate project; inspect root and per-platform terms before import. |
| OpenLane | https://github.com/The-OpenROAD-Project/OpenLane | Automated RTL-to-GDS flow integrating OpenROAD, Yosys, Magic, Netgen and related tools | Apache-2.0 LICENSE fetched. Upstream README says OpenLane 1 is in maintenance mode and recommends its successor flow for new work; keep for reproducibility/legacy use. |
| LibreLane | https://github.com/librelane/librelane | Successor flow infrastructure to OpenLane for open-source ASIC implementation | Candidate surfaced by OpenLane guidance; confirm current license, release state and PDK compatibility before import. |
| Yosys | https://github.com/YosysHQ/yosys | Verilog RTL synthesis framework | Candidate; verify root license and ABC/third-party component notices. |
| KLayout | https://github.com/KLayout/klayout | IC layout viewing, editing, scripting and design-rule workflows | Candidate; inspect exact license and binary/plugin terms. |
| ngspice | https://github.com/ngspice/ngspice | SPICE circuit simulator for analog, mixed-signal and device-level studies | Candidate; inspect license and model-card provenance. |
| xschem | https://github.com/StefanSchippers/xschem | Schematic capture and netlist generation for analog/mixed-signal design | Candidate; verify license and dependencies. |
| Magic VLSI | http://opencircuitdesign.com/magic/ | VLSI layout editor and design-rule checking | Official project site; source and license require separate upstream review. |
| SkyWater SKY130 PDK | https://github.com/google/skywater-pdk | Open process design kit for SkyWater 130 nm workflows | PDK files and technology collateral have separate terms; EDA licenses do not cover them. |
| IHP SG13G2 PDK | https://github.com/IHP-GmbH/IHP-Open-PDK | Open PDK for SG13G2 process research and fabrication workflows | Review PDK license, foundry terms, design rules and shuttle conditions separately. |

An open EDA tool does not make every PDK, standard-cell library, memory macro, technology file, foundry rule deck or generated layout freely redistributable.

## C. Humanoid robotics, dynamics, motion and actuator control

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| ros2_control | https://github.com/ros-controls/ros2_control | ROS 2 hardware abstraction, controller manager and control framework for robot joints/devices | README advertises Apache-2.0; drivers, controllers and dependencies retain their own licenses. |
| OCS2 | https://github.com/leggedrobotics/ocs2 | Nonlinear optimal control and model-predictive control; legged-robot examples and ROS 2 branch | BSD 3-Clause LICENSE fetched. |
| Pinocchio | https://github.com/stack-of-tasks/pinocchio | Rigid-body kinematics/dynamics, analytical derivatives, contact and optimization support; C++/Python | BSD 2-Clause LICENSE fetched. |
| Drake | https://github.com/RobotLocomotion/drake | Model-based robotics design, multibody simulation, systems modeling and optimization | BSD 3-Clause LICENSE fetched; optional solvers/dependencies need separate review. |
| ros2_controllers | https://github.com/ros-controls/ros2_controllers | Joint, trajectory, differential-drive and other ROS 2 controllers | Candidate; check package-level licenses and hardware assumptions. |
| acados | https://github.com/acados/acados | Embedded optimization and nonlinear model-predictive control | Candidate; verify license, solver dependencies and deployment constraints. |
| Ruckig | https://github.com/pantor/ruckig | Online trajectory generation with velocity, acceleration and jerk constraints | Candidate; verify community versus commercial licensing and edition boundaries. |
| SimpleFOC | https://github.com/simplefoc/Arduino-FOC | Field-oriented control library for brushless and supported motors | Candidate; verify hardware compatibility, license and safety limits. |
| ODrive | https://github.com/odriverobotics/ODrive | Motor-control ecosystem for brushless servo applications | Candidate; inspect firmware, hardware, tools and commercial terms separately. |
| moteus | https://github.com/mjbots/moteus | Brushless motor controller and actuator-control ecosystem | Candidate; verify firmware, hardware and accessory licenses independently. |

For a full-size biped, combine validated rigid-body and actuator models, joint torque/speed/thermal limits, contact/friction models, state estimation, trajectory generation, whole-body control, fall detection and safety-rated interlocks. Simulation is not a safety case; validate subsystems on guarded test stands before tethered walking trials.

## D. AI-assisted scientific discovery and laboratory automation

| Project / resource | Upstream | Capability | Rights / intake |
|---|---|---|---|
| AI Scientist / Agent Laboratory | https://github.com/SakanaAI/AI-Scientist | Autonomous research workflow concept for proposing, implementing, running and writing up ML experiments | Previously catalogued in Pass 6. Recheck current repository structure, code license, model-provider costs and reproducibility before deployment. |
| Biomni | https://github.com/snap-stanford/Biomni | Biomedical research agent environment and tool ecosystem | Previously catalogued in Pass 7; code license and external databases/tools are separate. |
| ToolUniverse | https://github.com/mims-harvard/ToolUniverse | Tool/API ecosystem for scientific and biomedical workflows | Previously catalogued in Pass 7; connected services have separate access terms, quotas and data rights. |
| Coscientist | https://github.com/gomesgroup/coscientist | AI-driven autonomous chemistry research and laboratory task planning | Discovery lead. Surfaced license is Apache-2.0 with Commons Clause; clause restricts selling the software. Do not label unrestricted open source; legal review required. |
| OpenHands | https://github.com/All-Hands-AI/OpenHands | Software-development agent framework potentially useful for coding and experiment orchestration | Previously catalogued in Pass 5; review current license, provider terms, sandbox permissions and execution controls. |

Scientific-agent safeguards:
1. Require citations and provenance for claims, datasets, protocols and computed results.
2. Separate hypothesis generation from execution approval; agents must not autonomously run hazardous wet-lab, high-voltage, high-pressure, biological or chemical procedures.
3. Log prompts, model/version, tool calls, environment, dependencies, random seeds, data versions and experiment outputs.
4. Use isolated, resource-limited environments; restrict filesystem, network, credentials and instrument access.
5. Require domain-expert review, independent replication and benchmark comparisons before accepting conclusions.
6. Track model weights, datasets, chemical structures, protocols and generated artifacts under separate rights and safety review.

## E. Next research queue

- Solid-state, sodium-ion, lithium-sulfur, metal-air and flow-battery modeling; degradation, thermal runaway and battery management systems.
- Electrolyzers, fuel cells, hydrogen storage, supercapacitors and electrochemical impedance workflows.
- Open-source analog/RF design, device modeling, semiconductor process simulation and chip verification.
- Motor design, actuator sizing, harmonic drives, series-elastic actuators, torque sensing and thermal design.
- Humanoid whole-body control, reinforcement learning, sim-to-real validation, gait datasets and open robot hardware.
- Autonomous scientific agents for materials, chemistry, physics, biology and engineering, with reproducibility and controlled tool execution.

## Research references

- BattMo: https://github.com/BattMoTeam/BattMo
- PyBOP: https://github.com/pybop-team/PyBOP
- liionpack: https://github.com/pybamm-team/liionpack
- OpenROAD: https://github.com/The-OpenROAD-Project/OpenROAD ; https://openroad.readthedocs.io/
- OpenLane and successor-flow guidance: https://github.com/The-OpenROAD-Project/OpenLane
- OCS2: https://github.com/leggedrobotics/ocs2
- Pinocchio: https://github.com/stack-of-tasks/pinocchio
- Drake: https://github.com/RobotLocomotion/drake
- ros2_control: https://github.com/ros-controls/ros2_control
- Autonomous laboratory agents and license scope: https://aidd-commons.github.io/aidd-commons/learn/scientific-agents/autonomous-laboratory-agents/
