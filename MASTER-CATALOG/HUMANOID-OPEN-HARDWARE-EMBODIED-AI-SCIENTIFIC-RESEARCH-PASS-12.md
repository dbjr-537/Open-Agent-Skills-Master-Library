# Humanoid Open Hardware, Embodied AI & Autonomous Scientific Research — Research Pass 12

**Research date:** 2026-12-10  
**Status:** upstream README and root-license inspection for selected projects. Catalog only; no third-party source trees, CAD, electronics, robot assets, datasets, model weights or binaries imported.

## A. Full-stack humanoid platforms and open hardware

| Project | Upstream | What it contributes | Rights / intake |
|---|---|---|---|
| RoboParty RP1 | https://github.com/Roboparty/RP1 | Full-stack agentic humanoid platform. README describes mechanical CAD, schematics, PCB layouts, Gerbers, BOM, assembly docs, Linux BSP, communication, robot descriptions, firmware, locomotion training and behavior learning. | Root LICENSE fetched: GNU GPL-3.0. Inspect subdirectories, hardware design files, third-party assets and model/data licenses separately before redistribution. |
| OpenLoong Dynamics Control | https://github.com/loongOpen/OpenLoong-Dyn-Control | Humanoid MPC and whole-body control framework designed for MuJoCo; README documents walking, jumping and obstacle-stepping examples based on the Qinglong robot model. | README fetched; root LICENSE path returned 404. Metadata-only until an applicable license is located. Do not copy source. |
| HoloMotion | https://github.com/HorizonRobotics/HoloMotion | Whole-body humanoid motion tracking/control research. README links HoloMotion model releases, training workflows and technical reports; newer releases describe broader command-following and teleoperation. | Root LICENSE fetched: Apache-2.0 for repository code. Model checkpoints, datasets, motion assets and external downloads require separate license and access-term checks. |
| MuJoCo | https://github.com/google-deepmind/mujoco | Physics simulation foundation for robot dynamics, contacts and control; already catalogued in Pass 7/10. | Apache-2.0 recorded previously; Menagerie robot assets have per-model terms. |
| Isaac Lab | https://github.com/isaac-sim/IsaacLab | Robot learning and simulation workflows, including reinforcement learning and sim-to-real research. | Previously listed as a candidate; review NVIDIA platform, asset, dataset and model terms separately. |
| ROS 2 / ros2_control | https://github.com/ros-controls/ros2_control | Robot middleware and hardware/controller interfaces for actuators and sensors; already catalogued in earlier passes. | ROS packages have package-level licenses; do not assume one license covers every driver or hardware integration. |

### Engineering topics to extract into future subcatalogs

- Mechanical structure: joint layout, link dimensions, CAD, fasteners, bearings, gearboxes and serviceability.
- Actuators: BLDC/PMSM motors, harmonic and cycloidal drives, series-elastic actuators, torque sensing, encoders and thermal limits.
- Electronics: motor drivers, power distribution, battery management, safety relays, emergency stops, communications and sensor interfaces.
- Control: state estimation, inverse dynamics, MPC, whole-body control, trajectory generation, contact planning and fall recovery.
- Learning: motion retargeting, imitation learning, reinforcement learning, teleoperation, demonstration datasets and sim-to-real evaluation.
- Validation: joint test stands, guarded subsystem testing, tethered gait tests, fault injection, thermal testing and documented stop conditions.

A public CAD file or a software license does not establish that a robot is safe to build or operate. Validate load ratings, electrical safety, actuator limits, structural fatigue, battery protection and emergency-stop behavior independently.

## B. Embodied AI and humanoid motion models

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| HoloMotion | https://github.com/HorizonRobotics/HoloMotion | Whole-body humanoid motion tracking and command-following research, with links to technical reports and model collections. | Apache-2.0 root code license fetched. Check each model/checkpoint, dataset, motion clip and training asset separately. |
| OpenLoong Dynamics Control | https://github.com/loongOpen/OpenLoong-Dyn-Control | MPC/WBC motion-control examples for a simulated humanoid. | No root LICENSE found in the inspected path; metadata-only. |
| RP1 | https://github.com/Roboparty/RP1 | Hardware/software/learning stack for an agentic humanoid. | GPL-3.0 root license fetched; hardware and asset-specific terms still require review. |
| LeRobot | https://github.com/huggingface/lerobot | Robot learning datasets, policies and hardware integrations; useful adjacent embodied-AI ecosystem. | Candidate for a dedicated inspection pass; code, dataset and pretrained-policy terms must be separated. |

## C. Autonomous scientific research agents

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| CMBAgent | https://github.com/CMBAgents/cmbagent | Agentic research harness that plans analyses, writes and runs Python scripts, checks results and produces reports. README describes a LangGraph implementation and a separate legacy AG2 branch. | README and root LICENSE fetched. Root LICENSE is MIT. Model providers, data sources, generated papers and experiment artifacts remain separately governed. |
| AI Scientist | https://github.com/SakanaAI/AI-Scientist | Autonomous ML research workflow; already catalogued in Pass 6. | Recheck current code license, model access, datasets, execution isolation and reproducibility before use. |
| Biomni | https://github.com/snap-stanford/Biomni | Biomedical research agent and tool environment; already catalogued in Pass 7. | Code, connected scientific databases, external APIs and biomedical data have separate access and reuse terms. |
| ToolUniverse | https://github.com/mims-harvard/ToolUniverse | Scientific/biomedical tool and API discovery/integration; already catalogued in Pass 7. | Tool adapters do not grant rights to external services or their data. |
| Coscientist | https://github.com/gomesgroup/coscientist | Autonomous chemistry research and laboratory planning lead. | Previously surfaced with Apache-2.0 plus Commons Clause; this is not unrestricted OSI-approved open source. Do not redistribute or commercialize without legal review. |

### Research-agent controls

1. Require source citations, provenance, and reproducible notebooks or scripts for factual scientific claims.
2. Separate literature review, hypothesis generation, code execution, physical experimentation and publication approval.
3. Use sandboxed execution with resource limits and no ambient credentials; grant network, filesystem and instrument access only when needed.
4. Require human approval before wet-lab, chemical, biological, high-voltage, high-pressure or other hazardous procedures.
5. Log model/version, prompts, tools, code, dependencies, environment, random seeds, datasets and output artifacts.
6. Evaluate against known baselines and independent replication; an agent-generated report is not itself scientific validation.

## D. Semiconductor process-design kit rights and readiness reminder

The IHP SG13G2 PDK is a useful open-hardware-adjacent research source: https://github.com/IHP-GmbH/IHP-Open-PDK. Its README describes a 130 nm BiCMOS PDK for analog/digital, mixed-signal and RF design. The inspected root LICENSE is Apache-2.0. However, the README explicitly labels SG13G2 as **early access** and says the open-source release is not yet intended for production use; SG13CMOS5L is preview-only. The process files, foundry conditions, shuttle access and third-party design assets must be reviewed independently. Keep this source in research status, not as a production-qualified manufacturing flow.

## E. Next research queue

- Open humanoid CAD/BOM/PCB repositories, dexterous hands, grippers, force-torque sensors and tactile sensing.
- Actuator design and motor-control firmware: FOC, encoder calibration, torque control, thermal modeling and safety interlocks.
- Humanoid datasets, motion retargeting, imitation learning and open-weight policy terms.
- Fuel-cell and electrolyzer models, hydrogen storage, supercapacitors and battery-management systems.
- Open-source semiconductor verification, analog/RF design, process simulation and PDK-specific reproducible flows.
- Scientific agents for materials discovery, physics, chemistry, biology and engineering with auditable execution.

## Inspection evidence and source links

- RP1 README and root LICENSE fetched through GitHub connector. Root license text is GNU GPL version 3.
- HoloMotion README and root LICENSE fetched through GitHub connector. Root license text is Apache License 2.0; README points to separate models, data and technical reports.
- CMBAgent README and root LICENSE fetched through GitHub connector. Root license text is MIT; README explains its research-analysis workflow and branch history.
- OpenLoong Dynamics Control README fetched; root LICENSE lookup returned 404, so source remains metadata-only.
- IHP Open PDK README and root LICENSE fetched. Root license text is Apache License 2.0; README identifies early-access/preview status and production-use limitation.

No upstream project source tree or model/data/hardware asset was imported by this research pass.
