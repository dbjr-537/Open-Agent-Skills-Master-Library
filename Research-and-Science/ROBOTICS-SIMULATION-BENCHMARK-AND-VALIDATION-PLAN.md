# Robotics Simulation Benchmark and Validation Plan

**Status:** Reusable test plan; no external simulator or robot has been run as part of this catalog update.  
**Review date:** 2026-12-10

## Goal

Compare candidate simulators and robotics stacks on representative tasks with controlled models, workloads and metrics. Avoid choosing a platform based only on feature lists or vendor demonstrations.

## Candidate stack matrix

| Candidate | Primary use | Key questions |
|---|---|---|
| ROS 2 + Gazebo | System integration, sensors, plugins | Does the target ROS distribution match the Gazebo release and plugins? |
| MuJoCo / MJX | Articulated dynamics and learning | Are contact behavior, model conversion and batch performance adequate? |
| Isaac Lab / Isaac Sim | GPU-parallel learning and sensor-rich scenes | What GPU, driver, OS and asset terms are required? |
| Genesis | Multi-physics and embodied learning | Which backend and APIs are stable for the selected task? |
| Drake | Dynamics, optimization and planning | Are supported OS and solver dependencies available? |
| Webots | Multi-robot prototyping | Are required robot models and sensors available with compatible terms? |

## Benchmark tasks

1. Load robot model and validate joint/link topology.
2. Forward and inverse kinematics.
3. Self-collision and environment collision queries.
4. Static balance and contact stability.
5. Joint trajectory tracking under saturation and delay.
6. Sensor simulation with noise, dropout and latency.
7. Walking or manipulation task with fixed scenario.
8. Batch environment throughput for learning.
9. ROS 2 bridge and controller integration.
10. Deterministic replay and fault injection.

## Measurements

- model load time and memory;
- simulation steps per second and real-time factor;
- CPU/GPU utilization and VRAM;
- contact stability and constraint behavior;
- sensor update rate and latency;
- ROS 2 message delay and dropped messages;
- controller deadline misses;
- reproducibility across seeds and machines;
- setup complexity and version compatibility;
- license and redistribution obligations for runtime, assets and dependencies.

## Reproducibility record

Store:
- OS/kernel, CPU, GPU, driver and accelerator runtime;
- simulator and ROS distribution exact versions;
- repository commit SHAs and package lockfiles;
- robot model revision and asset provenance;
- physics timestep, solver settings and random seeds;
- scenario definitions and test commands;
- raw logs, summaries and known limitations.

## Acceptance gates

- **Gate 0 — Rights:** license and asset terms documented.
- **Gate 1 — Model integrity:** joint graph, inertias, limits and collision geometry validated.
- **Gate 2 — Determinism:** repeated tests produce explainable, bounded variation.
- **Gate 3 — Integration:** controller and simulator interfaces pass contract tests.
- **Gate 4 — Robustness:** noise, latency, saturation and fault injection results documented.
- **Gate 5 — Hardware correlation:** simulator parameters compared against bench measurements.
- **Gate 6 — Deployment review:** independent safety analysis and staged commissioning approved.

Passing a simulation gate does not establish physical safety certification.
