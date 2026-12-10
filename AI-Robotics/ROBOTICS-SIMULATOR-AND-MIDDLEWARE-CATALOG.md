# Robotics Simulator and Middleware Catalog

**Status:** Research catalog; upstream projects are not imported by this document.  
**Review date:** 2026-12-10

## Purpose

Map reusable software for robot description, physics, sensor simulation, middleware, control, planning, and deployment. Select components by task and hardware rather than assuming one simulator is best for every stage.

## Core middleware and robot application framework

| Project | Upstream | Role | Rights / intake note |
|---|---|---|---|
| ROS 2 | https://github.com/ros2/ros2 | Robot middleware, nodes, topics, services, actions, lifecycle | Review distribution, package and dependency licenses |
| ros2_control | https://github.com/ros-controls/ros2_control | Controller manager and hardware abstraction | README describes open-source framework; verify exact package license and release |
| ros2_controllers | https://github.com/ros-controls/ros2_controllers | Joint, trajectory, effort and mobile-base controllers | Package-level review |
| micro-ROS | https://github.com/micro-ROS | ROS 2 integration for microcontrollers | Firmware, transport and vendor dependencies need review |
| MoveIt 2 | https://github.com/moveit/moveit2 | Manipulation planning, collision checking, servoing | BSD-3-Clause commonly stated; verify pinned release |
| Navigation2 | https://github.com/ros-navigation/navigation2 | Mobile robot navigation stack | Verify distribution compatibility and package licenses |
| BehaviorTree.CPP | https://github.com/BehaviorTree/BehaviorTree.CPP | Behavior-tree execution | Verify current license and plugins |
| Open-RMF | https://github.com/open-rmf | Multi-robot fleet coordination | Check each repository and deployment component |

## Physics and robotics simulators

| Project | Upstream | Best-fit role | Intake caution |
|---|---|---|---|
| Gazebo (gz-sim) | https://github.com/gazebosim/gz-sim | Robot worlds, sensors, plugins, ROS integration | Pin Gazebo release with ROS distribution and plugins |
| MuJoCo | https://github.com/google-deepmind/mujoco | Articulated-body dynamics, contact, control research | Apache-2.0 core is reported; bundled assets and integrations may differ |
| MuJoCo Menagerie | https://github.com/google-deepmind/mujoco_menagerie | Robot MJCF models | Each robot directory can carry its own license |
| Isaac Lab | https://github.com/isaac-sim/IsaacLab | GPU-parallel robot learning, RL and imitation learning | BSD-3-Clause framework; simulator, assets and dependencies have separate terms |
| Isaac Sim | https://github.com/isaac-sim/IsaacSim | High-fidelity scene, sensor and SIL/HIL simulation | Repository code and Omniverse SDK/assets have distinct terms |
| Genesis | https://github.com/Genesis-Embodied-AI/Genesis | General-purpose physics and embodied-AI simulation | Verify exact release, backend and asset licenses |
| Newton | https://github.com/newton-physics/newton | GPU-accelerated physics for robotics | Check API maturity and backend/dependency licenses |
| Webots | https://github.com/cyberbotics/webots | Accessible multi-robot simulation and education | Apache-2.0 commonly stated; check robot/world assets |
| Drake | https://github.com/RobotLocomotion/drake | Multibody dynamics, optimization and model-based control | BSD-3-Clause commonly stated; solver dependencies differ |
| PyBullet / Bullet | https://github.com/bulletphysics/bullet3 | Rigid-body physics and Python prototyping | Core license and bundled assets must be checked |
| CoppeliaSim | https://github.com/CoppeliaRobotics | Robotics simulation and scripting | Product edition licensing is not equivalent to permissive open source |

## Robot learning and manipulation

- Gymnasium: https://github.com/Farama-Foundation/Gymnasium
- Gymnasium Robotics: https://github.com/Farama-Foundation/Gymnasium-Robotics
- robosuite: https://github.com/ARISE-Initiative/robosuite
- robomimic: https://github.com/ARISE-Initiative/robomimic
- ManiSkill: https://github.com/haosulab/ManiSkill
- LeRobot: https://github.com/huggingface/lerobot
- OpenPI: https://github.com/Physical-Intelligence/openpi
- Octo: https://github.com/octo-models/octo
- MoveIt Task Constructor: https://github.com/moveit/moveit_task_constructor

Robot-learning code, pretrained checkpoints, robot demonstrations, and robot hardware designs are separate rights objects. Check dataset consent, recording terms, model terms, and per-robot asset licenses.

## Model and geometry standards

- URDF and Xacro: robot kinematic and link descriptions in ROS ecosystems.
- SDF: simulation world and model description used by Gazebo.
- MJCF: MuJoCo model format.
- USD: scene and asset interchange in Omniverse-centered workflows.
- ros2_control hardware interfaces: abstract command/state channels between controllers and real or simulated devices.

Maintain one canonical engineering model and generate/validate simulator-specific representations. Do not assume URDF, SDF, MJCF and USD encode identical physical semantics.

## Selection guide

- Low-cost CPU-first prototyping: start with ROS 2 + Gazebo or MuJoCo; benchmark the actual robot model.
- Humanoid locomotion and large RL batches: compare MuJoCo/MJX, Isaac Lab and Genesis on the same task and hardware.
- Manipulator planning: ROS 2 + MoveIt 2, with Gazebo or MuJoCo for integration tests.
- Multibody optimization and trajectory design: Drake.
- Embedded controller integration: ros2_control plus micro-ROS or a narrowly scoped custom hardware interface.
- Photorealistic cameras and synthetic data: evaluate Isaac Sim, accounting for GPU and asset licensing.

## Mandatory intake record

For each upstream project capture: canonical URL, owner, exact commit/tag, release date, root and nested licenses, notices, model/asset terms, supported OS/GPU, simulator version, ROS distribution, dependency lockfile, import status, and test evidence. Catalogued does not mean copied or installed.
