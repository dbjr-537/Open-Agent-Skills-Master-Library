# Robotics Simulation Benchmark and Reproducibility Plan

## Objective

Make simulator and robot-learning comparisons repeatable and meaningful. A benchmark must identify the exact robot model, physics settings, task distribution, policy, seeds and hardware.

## Benchmark families

1. **Rigid-body and contact:** free fall, pendulum, joint limits, impacts, foot contact, grasp stability.
2. **Kinematics:** forward/inverse kinematics, singularities, reachability, self-collision.
3. **Dynamics and control:** trajectory tracking, disturbance rejection, actuator saturation, latency.
4. **Locomotion:** standing, stepping, turning, slopes, stairs, uneven terrain, recovery.
5. **Manipulation:** reach, grasp, lift, place, force-limited contact and clutter.
6. **Perception and localization:** camera/lidar noise, occlusion, drift, dropped frames.
7. **System integration:** ROS 2 timing, network loss, controller restarts, HIL behavior.
8. **Sim-to-real:** compare predicted and measured trajectories, contacts, energy and thermal response.

## Reproducibility record

- Repository commit and dirty working-tree status
- Robot model and asset hashes
- Simulator, physics engine, renderer and plugin versions
- OS, driver, GPU, CPU and memory
- Solver, timestep, substeps, contact parameters and precision
- Random seeds and all randomization distributions
- Policy checkpoint, code commit and inference runtime
- Dataset version, license, provenance and train/test split
- Run command, environment variables and configuration files
- Raw output logs and metrics with units
- Failures, exclusions and manual interventions

## Metrics and reporting

Report median, mean, standard deviation and confidence intervals where appropriate. Include all attempted trials, not only successful runs. Report simulation wall-clock speed separately from simulated time. Include energy, thermal and safety metrics, not only task success.

## Benchmark validity checks

- Validate physics against analytical cases and measured hardware.
- Run sensitivity analyses for contact, friction, mass and timestep.
- Keep test environments and seeds held out from training.
- Compare learned policy to a transparent baseline.
- Test multiple independent seeds and report variance.
- Distinguish simulation-only results from hardware evidence.
- Publish failed runs and exclusions with reasons.
- Verify dataset and asset licenses before redistributing benchmark packages.

## Suggested tools

MuJoCo, Gazebo, Isaac Lab, Webots, Drake, PyBullet, Genesis, Gymnasium, LeRobot, robomimic, Stable-Baselines3, ROS 2 bag and standard profiling tools. Each has different physics and licensing boundaries; pin exact versions and avoid claiming direct equivalence across engines.
