# Robotics Simulation and Engineering — Research Pass 12

**Date:** 2026-12-10  
**Scope:** Robotics middleware, physics simulation, humanoid digital twins, robot learning, motion planning, control and hardware validation.  
**Import status:** Catalogued only unless a source tree is explicitly recorded in the import log.

## Research highlights

### Simulation and robot learning
- NVIDIA Isaac Lab describes an open-source framework for robot-policy training using reinforcement and imitation learning; NVIDIA identifies BSD-3-Clause for Isaac Lab. Isaac Sim, assets and dependencies have separate licensing and hardware considerations. Source: https://developer.nvidia.com/isaac/lab
- MuJoCo is a strong candidate for articulated-body dynamics and contact simulation; check its current Apache-2.0 license and separate model/asset terms. https://github.com/google-deepmind/mujoco
- Gazebo provides worlds, sensor simulation and ROS ecosystem integration; pin Gazebo release, ROS distribution and plugins together. https://github.com/gazebosim/gz-sim
- Genesis, Newton and MuJoCo Playground are additional candidates for high-throughput or GPU-based embodied learning. Verify API maturity, backend compatibility and exact license at the selected revision.
- Webots and Drake remain useful alternatives for multi-robot simulation and model-based dynamics/optimization.

### Middleware and control
- ROS 2 provides the middleware foundation.
- ros2_control defines controller and hardware interfaces and documents simulator integrations including Gazebo and MuJoCo. https://control.ros.org/
- MoveIt 2 supports manipulation planning and collision checking. https://github.com/moveit/moveit2
- Navigation2 is relevant to mobile bases and autonomous navigation. https://github.com/ros-navigation/navigation2
- micro-ROS is a candidate for resource-constrained embedded devices. https://github.com/micro-ROS

### Robot learning and data
- Gymnasium and Gymnasium Robotics provide standardized RL interfaces and tasks.
- robosuite, robomimic and ManiSkill cover manipulation simulation and learning.
- LeRobot, OpenPI and Octo are candidates for policy/data workflows; inspect checkpoints, datasets and hardware adapters independently.
- Robot demonstrations may contain personal, workplace or facility information. Check consent, retention, privacy and redistribution rights.

## Rights and compatibility warnings

1. Isaac Lab framework license does not automatically license Isaac Sim SDK, robot assets, environments, checkpoints or third-party packages.
2. MuJoCo Menagerie robot model folders can carry distinct licenses; inspect the individual robot directory.
3. ROS 2 package licenses and release support can vary; verify the exact distribution and package version.
4. Model checkpoints, training datasets, CAD files and robot hardware designs are distinct assets with independent terms.
5. A repository with an open-source code license may still depend on commercial simulator components or restricted datasets.
6. Do not repackage a project until all root, nested, dependency, asset and model terms are recorded.

## New local engineering documents

- [Simulator and middleware catalog](../AI-Robotics/ROBOTICS-SIMULATOR-AND-MIDDLEWARE-CATALOG.md)
- [Humanoid simulation and digital-twin architecture](../AI-Robotics/HUMANOID-SIMULATION-AND-DIGITAL-TWIN-ARCHITECTURE.md)
- [ROS 2 control and hardware integration](../AI-Robotics/ROS2-CONTROL-AND-HARDWARE-INTEGRATION-PLAYBOOK.md)
- [Robot learning and locomotion R&D](../AI-Robotics/ROBOT-LEARNING-AND-LOCOMOTION-RD.md)
- [Actuator, sensor and power-system modeling](../AI-Robotics/ACTUATOR-SENSOR-AND-POWER-SYSTEM-MODELING.md)
- [Simulation benchmark and validation plan](ROBOTICS-SIMULATION-BENCHMARK-AND-VALIDATION-PLAN.md)

## Intake queue

Priority order for follow-up:
1. Pin ROS 2 + Gazebo + ros2_control compatibility matrix.
2. Inspect exact licenses and release tags for MuJoCo, Isaac Lab, Genesis, Newton, Drake, Webots, MoveIt 2 and micro-ROS.
3. Review robot model asset repositories individually, preserving per-model licenses.
4. Build a minimal sample humanoid model in a dedicated local folder only after model provenance and licensing are clear.
5. Benchmark a CPU-first stack and a GPU-learning stack on identical scenarios.
6. Add hardware-specific interfaces only after actuator and sensor datasheets are available.

**No upstream source trees, robot CAD, model weights, datasets, firmware or simulator assets were copied in this research pass.**
