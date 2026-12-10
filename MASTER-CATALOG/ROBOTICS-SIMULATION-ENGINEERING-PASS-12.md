# Robotics Simulation and Engineering — Research Pass 12

**Date:** 2026-12-10  
**Scope:** Robotics middleware, physics simulation, humanoid digital twins, robot learning, motion planning, CAD/actuation, sensors and hardware-in-the-loop validation.

## Main discovery groups

### Middleware and integration
- ROS 2: https://github.com/ros2/ros2
- ros2_control: https://github.com/ros-controls/ros2_control
- micro-ROS: https://github.com/micro-ROS
- MoveIt 2: https://github.com/moveit/moveit2
- Navigation2: https://github.com/ros-navigation/navigation2
- Open-RMF: https://github.com/open-rmf/rmf

### Physics, simulation and digital twins
- Gazebo Sim: https://github.com/gazebosim/gz-sim
- MuJoCo: https://github.com/google-deepmind/mujoco
- Isaac Lab: https://github.com/isaac-sim/IsaacLab
- Isaac Sim: https://github.com/isaac-sim/IsaacSim
- Webots: https://github.com/cyberbotics/webots
- PyBullet: https://github.com/bulletphysics/bullet3
- Drake: https://github.com/RobotLocomotion/drake
- Genesis: https://github.com/Genesis-Embodied-AI/Genesis
- Newton: https://github.com/newton-physics/newton

### Planning, dynamics and estimation
- OMPL: https://github.com/ompl/ompl
- Pinocchio: https://github.com/stack-of-tasks/pinocchio
- Crocoddyl: https://github.com/loco-3d/crocoddyl
- OCS2: https://github.com/leggedrobotics/ocs2
- robot_localization: https://github.com/cra-ros-pkg/robot_localization
- RTAB-Map: https://github.com/introlab/rtabmap

### Robot learning and manipulation
- LeRobot: https://github.com/huggingface/lerobot
- robomimic: https://github.com/ARISE-Initiative/robomimic
- robosuite: https://github.com/ARISE-Initiative/robosuite
- ManiSkill: https://github.com/haosulab/ManiSkill
- Gymnasium Robotics: https://github.com/Farama-Foundation/Gymnasium-Robotics
- OpenPI: https://github.com/Physical-Intelligence/openpi
- Octo: https://github.com/octo-models/octo

### CAD, actuators and sensors
- FreeCAD: https://github.com/FreeCAD/FreeCAD
- OpenSCAD: https://github.com/openscad/openscad
- CadQuery: https://github.com/CadQuery/cadquery
- ODrive: https://github.com/odriverobotics/ODrive
- SimpleFOC: https://github.com/simplefoc/Arduino-FOC
- OpenCV: https://github.com/opencv/opencv
- Point Cloud Library: https://github.com/PointCloudLibrary/pcl
- GTSAM: https://github.com/borglab/gtsam

## Engineering conclusions

1. Use version-matched ROS 2 + Gazebo for integration testing of the software stack.
2. Use MuJoCo or another contact-capable physics engine for control and locomotion research.
3. Use Isaac Lab when parallel GPU training and its compute requirements are justified.
4. Keep the humanoid model traceable to CAD-derived mass properties, inertias, joint limits and actuator curves.
5. Use baseline controllers before learned policies; retain an independent safety controller for any hardware test.
6. Treat robot meshes, model weights, datasets, firmware, simulator plugins and bundled worlds as separately licensed assets.

## Rights and import status

This pass is a discovery and original-documentation pass. The source register records candidates and notes selected license cautions. Exact release tags, dependency licenses, robot-model asset terms, data rights and commercial-use conditions must be verified before redistribution. No third-party source trees, robot models, firmware, weights, datasets or simulator assets were imported.

## Local deliverables

- [Robotics simulation and middleware catalog](../../AI-Robotics/ROBOTICS-SIMULATION-AND-MIDDLEWARE-CATALOG.md)
- [Humanoid digital-twin and model template](../../AI-Robotics/HUMANOID-DIGITAL-TWIN-AND-URDF-MJCF-TEMPLATE.md)
- [Robot learning and locomotion pipeline](../../AI-Robotics/ROBOT-LEARNING-AND-LOCOMOTION-PIPELINE.md)
- [Hardware-in-the-loop and safety validation](../../AI-Robotics/HARDWARE-IN-THE-LOOP-AND-SAFETY-VALIDATION.md)
- [CAD, actuation and sensor engineering](../../AI-Robotics/ROBOTICS-CAD-ACTUATION-AND-SENSOR-ENGINEERING.md)
- [Simulation benchmark and reproducibility](../ROBOTICS-SIMULATION-BENCHMARK-AND-REPRODUCIBILITY.md)
