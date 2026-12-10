# Robotics Source Import — Research Pass 13

**Date:** 2026-12-10  
**Status:** First complete source-tree import on this pass  
**Repository branch:** `robotics-source-imports`

## Imported project

### gazebosim/ros_gz_project_template

- Upstream: https://github.com/gazebosim/ros_gz_project_template
- Pinned revision: `535ed4b365dadacc4bfedfa2260ad253feea91bd`
- Upstream commit date: 2026-11-30
- Declared license: Apache-2.0
- Local directory: `GitHub/gazebosim--ros_gz_project_template/`
- Import size: **30 of 30 upstream text/configuration files** in the recursive Git tree.
- Original `LICENSE`, `README.md`, package manifests, CMake files, launch files, bridge configuration, RViz configs, SDF robot models, Gazebo plugin example code and world file were preserved.
- Git blob hashes of the imported files match the upstream tree entries.

See the [in-folder upstream import record](../GitHub/gazebosim--ros_gz_project_template/UPSTREAM-IMPORT-RECORD.md).

## What this gives the library

This is a working starter structure for ROS 2 + Gazebo projects: example application and bringup packages, bridge configuration, launch files, robot description packages, SDF models/worlds, and an example Gazebo system plugin. It is not a general-purpose humanoid robot controller.

## Validation status

- [x] Canonical upstream repository confirmed.
- [x] Exact upstream revision pinned.
- [x] Root repository license inspected and copied.
- [x] Recursive upstream file tree enumerated.
- [x] All 30 text/configuration file blobs fetched.
- [x] Imported file blob hashes match upstream tree.
- [ ] Build with a selected ROS 2 distribution and matching Gazebo release.
- [ ] Run the upstream example launch flows.
- [ ] Review dependency and bundled asset licenses.
- [ ] Security review launch files, plugins and runtime permissions.
- [ ] HIL or physical hardware validation (not applicable to this starter import yet).

## Next source candidates

These have been identified but **not imported** in this pass:

| Project | License indicated by upstream | Intended role |
|---|---|---|
| https://github.com/ros-controls/ros2_control | Apache-2.0 | Controller manager and hardware abstraction |
| https://github.com/ros-controls/ros2_control_demos | Apache-2.0 | Controller and hardware-interface examples |
| https://github.com/ros-controls/gz_ros2_control | Apache-2.0 | Gazebo integration for ros2_control |
| https://github.com/moveit/moveit2 | BSD-3-Clause | Manipulator motion planning |
| https://github.com/PickNikRobotics/pick_ik | BSD-3-Clause | Inverse-kinematics solver |

Each candidate requires its own exact revision, license and dependency review before copying.

## Scope and limitations

This import copies source/configuration files only. It does not include compiled binaries, external ROS packages, simulator runtimes, model weights, third-party datasets or the full dependency closure. Source presence does not mean the project has been built, tested, security-reviewed, or approved for physical robot use.
