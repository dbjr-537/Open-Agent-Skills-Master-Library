# Robotic Hands, Motor Control, Battery Management & Hydrogen Systems — Research Pass 13

**Research date:** 2026-12-10  
**Status:** selected upstream README and root-license inspection. Catalog only; no source trees, CAD, PCB layouts, hardware, firmware binaries, datasets or model weights imported.

## A. Dexterous hands, grippers and manipulation hardware

| Project / resource | Upstream | Capability | Rights / intake |
|---|---|---|---|
| Tendra Hand | https://github.com/Danielloka/tendra-hand | Tendon-driven, 3D-printed robotic hand. README describes ESP32-S3 control, a MuJoCo digital twin, AI/learning integration and a V0 prototype; V1 full five-finger/20-joint design is described as designed and simulated, with physical build in progress. | README and root LICENSE fetched. Root code license is Apache-2.0. Verify CAD, printed parts, third-party servo and model/data terms individually. Do not treat planned BOM/build-guide releases as already available. |
| RUKA hand | https://ruka-hand.github.io/ | Tendon-driven, human-sized dexterous hand with open assembly/design materials and learning-oriented control. RUKA-v2 adds wrist mobility and finger abduction/adduction. | Official project pages surfaced; the exact source repository/license was not confirmed in this inspection. Metadata-only until exact upstream source and terms are verified. |
| BiDexHand | https://github.com/ | 3D-printed tendon-driven dexterous hand lead; discovery source describes 16 actuated degrees of freedom and ROS 2 control/calibration packages. | Exact upstream repository not confirmed in this pass; do not import or treat the discovery listing as a license grant. |
| TriFinger Edu / Open Dynamic Robot Initiative | https://github.com/open-dynamic-robot-initiative | Dexterous manipulation platform with three fingers, torque-controlled joints and open hardware/software ecosystem. | Discovery lead. Inspect the exact hardware and software repositories and their separate licenses before reuse. |
| Robotic hands and grippers discovery index | https://holocraft.dev/projects/hands-and-grippers | Curated lead list for printable hands, grippers, servos, tendons, BOMs and control packages. | Index only; each linked project needs its own upstream and license review. |

## B. BLDC/PMSM motor control, actuators and embedded firmware

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| SimpleFOC | https://github.com/simplefoc/Arduino-FOC | Cross-platform field-oriented control for BLDC and stepper motors; supports position, velocity and torque-control use cases with compatible sensors/drivers. | README and root LICENSE fetched. Root license is MIT. Verify each board, driver, sensor and example dependency. |
| Spectral Micro BLDC Controller | https://github.com/Source-Robotics/Spectral-Micro-BLDC-controller | Compact FOC controller and firmware with encoder/current sensing and CAN/UART; README describes position, speed, torque and impedance modes. | README and root LICENSE fetched. Firmware root license is GPL-3.0. Hardware files and third-party binaries/components need separate terms. README cautions that hardware/software remain in development. |
| SF-Motion BLDC platform | https://github.com/DeepakRajasekaran/bldc | STM32 BLDC/PMSM FOC platform with firmware, custom motor-driver hardware, KiCad design, Gerbers/BOM and Python/GUI tools. | Discovery result inspected; exact root license and revision need follow-up before import. |
| xESC2 | https://github.com/k3oni/xESC2 | Sensored/sensorless BLDC ESC design; FOC and torque/speed/position modes described in README. | Candidate; inspect current source and license file before reuse. |
| OpenESC | https://github.com/sidharthmohannair/OpenESC | BLDC ESC firmware/hardware lead; README describes open-loop and back-EMF feedback work. | README search result reports MIT; fetch current LICENSE and inspect hardware/firmware boundaries before importing. |
| Nautilus Controller | https://github.com/JorgeMaker/NautilusController | Early-stage BLDC controller/robotic actuator concept with encoder, CAN/serial plans and SimpleFOC-based control. | Discovery lead; README says development is early and changing. Verify license and hardware completeness. |
| EFeru BLDC FOC | https://github.com/EFeru/bldc-motor-control-FOC | MATLAB/Simulink FOC implementation and embedded-control examples. | GitHub listing reports GPL-3.0; verify current LICENSE and MATLAB/toolbox requirements before import. |

For humanoid actuator selection, record continuous and peak torque, speed, voltage/current, thermal path, gear ratio, backlash, torque sensing, encoder resolution, control-loop rate, fault behavior and mechanical fail-safe. A firmware feature list is not evidence of safe joint performance.

## C. Battery management and storage-system platforms

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| foxBMS 2 | https://github.com/foxBMS/foxbms-2 | Modular BMS hardware/software platform. README explicitly lists lithium-ion, solid-state, lithium-sulfur, sodium-ion, lithium-ion capacitors, supercapacitors, redox-flow batteries and fuel cells as target storage technologies. | README fetched. Root LICENSE path did not resolve in the inspected repository, so license is pending; metadata-only until the correct license and hardware terms are confirmed. |
| diyBMS v4 | https://github.com/stuartpittaway/diyBMSv4 | Open battery-monitor/BMS project lead, particularly for modular stationary storage and powerwall use cases. | Discovery result only; inspect exact release, electrical design, safety documentation and license before use. |
| GreenBMS SmartBMS | https://github.com/Green-bms/SmartBMS | Open-source smart BMS hardware/software project. | Search result reports CC BY-SA 4.0 and OSHWA certification. Verify current source, certification scope, hardware revisions and all component terms before reuse. |
| Battery System Designer (BaSD) | https://github.com/foxBMS/BaSD | Requirements-driven battery-system design lead within the foxBMS ecosystem. | Discovery lead; inspect exact repository and license independently. |

A BMS source repository is not a validated battery safety system. Cell chemistry, balancing, isolation monitoring, contactors, fusing, thermal sensing, fault detection, firmware verification and pack certification require engineering review and testing.

## D. Fuel cells, electrolyzers and hydrogen-system simulation

| Project | Upstream | Capability | Rights / intake |
|---|---|---|---|
| OpenFCST | https://openfcst.org/ | Finite-element mathematical modeling toolbox for polymer-electrolyte fuel cells, electrodes and membrane-electrode assemblies; MIT license stated on official project site. | Official site and release archive inspected. Older release v0.3 is listed; development/release freshness must be assessed. It is not a confirmed GitHub source import. |
| OPEM | https://github.com/ECSIM/opem | Python PEM fuel-cell simulation with static/dynamic model families and operating-parameter analysis. | README and root LICENSE fetched. Root license is MIT. Check model assumptions, validation range and dependency terms. |
| AlphaPEM | https://github.com/gassraphael/AlphaPEM | Julia physics-based dynamic PEM fuel-cell model; supports polarization and EIS profiles and parameter calibration. | README and root LICENSE fetched. Root license is BSD-3-Clause. README describes an ongoing research project and notes newer work may not yet be publicly released. |
| POSST | https://github.com/ZBT-Tools/POSST | Python open-source transient fuel-cell-system simulation using control-oriented, mean-value and lumped-parameter models. | README and root LICENSE fetched. Root license is MIT. |
| MESSpy | https://github.com/pielube/MESSpy | Multi-energy-system simulation, including renewable energy communities and hydrogen-integrated systems. | Discovery lead; verify exact license, model scope and current maintenance. |
| OpEnCellS | https://github.com/fabmid/Open-Energy-Cell-Simulation | Python multi-energy system model and optimization; includes batteries, fuel cells, electrolyzers and hydrogen storage. | Discovery lead; inspect current LICENSE, dependencies and validation before import. |
| energysim | https://github.com/dgusain1/energysim | Co-simulation lead for PV, batteries, PEM electrolyzers and hydrogen storage. | Discovery lead; verify license, maturity and physical-model validation. |
| AEC-Modelling | https://github.com/Lingkangjin/AEC-Modelling | Alkaline-electrolyzer thermo-electrochemical model with parameter fitting and stack thermal models. | Discovery lead; inspect license, datasets and calibration limits before import. |
| MiGUEL | https://github.com/pdb-94/miguel | Python renewable-energy hybrid-system simulator with battery storage, electrolyzer, hydrogen storage and fuel-cell components. | Discovery lead; verify license and model/data provenance. |

## E. Engineering and safety integration notes

1. Keep battery-cell chemistry, BMS firmware, hardware PCB, calibration datasets and certification documents as separate records.
2. Keep fuel-cell electrochemistry, balance-of-plant, compressor/pump controls, hydrogen storage and system dispatch models separate.
3. Treat hydrogen leak detection, ventilation, pressure relief, ignition control and safe shutdown as independent engineering requirements.
4. Treat actuator control firmware as a component, not a complete safety function. Add independent current limits, watchdogs, mechanical stops, thermal shutdown and emergency-stop architecture.
5. For every model, record governing equations, assumptions, calibration range, validation datasets, numerical solver, units and known failure modes.

## F. Next research queue

- Open-source hand tactile sensors, force/torque sensors, slip detection and grasp datasets.
- Humanoid joint modules, integrated actuators, harmonic/cycloidal gear designs and series-elastic actuators.
- BMS hardware reference designs, cell balancing, state-of-charge/state-of-health estimation and pack fault diagnostics.
- Solid-oxide fuel cells, alkaline/PEM electrolyzers, hydrogen storage and system-level techno-economic optimization.
- Battery thermal runaway modeling, pack cooling, high-voltage isolation and safety validation.

## Inspection evidence

- Tendra Hand README and root LICENSE fetched; Apache-2.0 root license observed.
- SimpleFOC README and root LICENSE fetched; MIT root license observed.
- Spectral Micro README and root LICENSE fetched; GPL-3.0 root license observed.
- foxBMS 2 README fetched; root LICENSE path not found in this inspection, so rights remain pending.
- OPEM README and root LICENSE fetched; MIT root license observed.
- AlphaPEM README and root LICENSE fetched; BSD-3-Clause root license observed.
- POSST README and root LICENSE fetched; MIT root license observed.
- OpenFCST official website states MIT and provides release archives; source freshness and current development status need separate review.

No upstream source trees, CAD, PCB layouts, hardware, firmware binaries, datasets or model weights were imported in this pass.
