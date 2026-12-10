# Robotics Simulation and Middleware Catalog

**Status:** Research catalog; upstream projects are linked, not imported.  
**Purpose:** Select interoperable open robotics foundations for mobile robots, manipulators, humanoids, industrial cells, and research platforms.

## Core middleware and robot application frameworks

| Project | Primary role | Upstream | Intake notes |
|---|---|---|---|
| ROS 2 | Distributed robot middleware, nodes, topics, services, actions | https://github.com/ros2/ros2 | Pin a supported ROS distribution and its compatible packages. |
| ros2_control | Hardware abstraction, controllers, transmission interfaces | https://github.com/ros-controls/ros2_control | Review controller and hardware-interface versions together. |
| micro-ROS | ROS 2 concepts on microcontrollers | https://github.com/micro-ROS/micro_ros_setup | Check MCU/RTOS support and memory footprint. |
| MoveIt 2 | Manipulator planning, collision checking, execution | https://github.com/moveit/moveit2 | Planner plugins and robot description must be version-compatible. |
| Navigation2 | Mobile robot navigation | https://github.com/ros-navigation/navigation2 | Includes planning, behavior trees, localization integration and recovery patterns. |
| BehaviorTree.CPP | Reactive behavior trees | https://github.com/BehaviorTree/BehaviorTree.CPP | Keep safety-critical interlocks outside untrusted behavior-tree logic. |
| Open-RMF | Multi-robot / facility orchestration | https://github.com/open-rmf/rmf | Useful for fleet and building-level coordination. |
| Orocos KDL | Kinematics and dynamics library | https://github.com/orocos/orocos_kinematics_dynamics | Verify maintained packages and bindings for selected platform. |

## Physics and robot simulators

| Project | Best-fit workload | Upstream | Notes |
|---|---|---|---|
| Gazebo Sim | ROS-integrated robot, sensor and environment testing | https://github.com/gazebosim/gz-sim | Pair the Gazebo release with the selected ROS 2 distribution; do not start new work on Gazebo Classic. |
| MuJoCo | Contact dynamics, articulated systems, control and learning | https://github.com/google-deepmind/mujoco | Apache-2.0 core; model assets and add-ons can have separate terms. |
| NVIDIA Isaac Lab | GPU-parallel robot learning, RL and imitation learning | https://github.com/isaac-sim/IsaacLab | BSD-3-Clause framework; Isaac Sim, assets, extensions and dependencies have separate requirements. |
| NVIDIA Isaac Sim | High-fidelity rendering, synthetic sensors, SIL/HIL | https://github.com/isaac-sim/IsaacSim | Check platform, GPU, Omniverse/Kit and asset licensing before choosing. |
| Webots | Accessible GUI simulation and teaching | https://github.com/cyberbotics/webots | Apache-2.0 code; inspect robot/world assets separately. |
| PyBullet | Python experiments and lightweight physics | https://github.com/bulletphysics/bullet3 | Zlib/Bullet terms; check release activity and bundled assets. |
| Drake | Model-based design, optimization, planning and verification | https://github.com/RobotLocomotion/drake | BSD-3-Clause; useful for dynamics and trajectory optimization. |
| Genesis | Multi-physics simulation and robot learning | https://github.com/Genesis-Embodied-AI/Genesis | Verify current APIs, supported backends and asset terms. |
| SAPIEN / ManiSkill | Manipulation simulation and learning | https://github.com/haosulab/ManiSkill | Code, datasets and robot assets may have different licenses. |

## Planning, estimation and control

- OMPL — sampling-based motion planning: https://github.com/ompl/ompl
- Pinocchio — rigid-body kinematics and dynamics: https://github.com/stack-of-tasks/pinocchio
- Crocoddyl — optimal control and trajectory optimization: https://github.com/loco-3d/crocoddyl
- OCS2 — optimal control for legged and mobile robots: https://github.com/leggedrobotics/ocs2
- TSID — task-space inverse dynamics: https://github.com/stack-of-tasks/tsid
- RBDL — rigid-body dynamics library: https://github.com/rbdl/rbdl
- robot_localization — state estimation for ROS: https://github.com/cra-ros-pkg/robot_localization
- slam_toolbox — 2D SLAM: https://github.com/SteveMacenski/slam_toolbox
- RTAB-Map — RGB-D, stereo and lidar SLAM: https://github.com/introlab/rtabmap

## Robot learning and datasets

- LeRobot — robot learning datasets, policies and hardware integrations: https://github.com/huggingface/lerobot
- robomimic — robot learning benchmarks and datasets: https://github.com/ARISE-Initiative/robomimic
- RL Games — GPU-accelerated RL training: https://github.com/Denys88/rl_games
- Stable-Baselines3 — reinforcement-learning algorithms: https://github.com/DLR-RM/stable-baselines3
- Gymnasium — standard RL environments API: https://github.com/Farama-Foundation/Gymnasium
- D4RL — offline RL datasets and benchmarks: https://github.com/Farama-Foundation/D4RL
- Open X-Embodiment / RT-X — cross-robot dataset research: https://github.com/google-deepmind/open_x_embodiment

## Import and license gates

1. Inspect the root license and every nested asset, robot description, mesh, texture, dataset and model-weight license.
2. Record source commit/tag, date, package versions, build instructions and dependency lockfiles.
3. Treat robot URDF/SDF/MJCF files as potentially separately licensed assets.
4. Check data collection consent, privacy, redistribution and usage restrictions for demonstrations and video.
5. Do not label a repository open source solely because its code is public.
6. Keep imported upstream trees separate under `GitHub/<Owner>--<Repo>/`; this catalog does not copy them.

## Recommended evaluation matrix

Score each candidate for: supported platforms; ROS 2 compatibility; simulator fidelity; contact stability; sensor models; deterministic replay; headless operation; parallel environments; real-time performance; hardware abstraction; community health; license clarity; and sim-to-real evidence.

## Source references

- ROS 2: https://docs.ros.org/en/rolling/
- Gazebo: https://gazebosim.org/docs/
- Isaac Lab: https://docs.nvidia.com/isaaclab/
- MuJoCo: https://mujoco.readthedocs.io/
- MoveIt 2: https://moveit.picknik.ai/
- Drake: https://drake.mit.edu/
