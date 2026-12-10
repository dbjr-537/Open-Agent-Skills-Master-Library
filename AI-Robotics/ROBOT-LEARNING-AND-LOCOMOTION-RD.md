# Robot Learning and Locomotion R&D

**Status:** Research and experiment design; no policy is certified for physical deployment.  
**Review date:** 2026-12-10

## Research tracks

### 1. Classical control baseline
Establish inverse-kinematics, whole-body control, centroidal or simplified dynamics, state estimation, gait phase logic and bounded feedback controllers before comparing learned methods. Keep the baseline reproducible.

### 2. Reinforcement learning
Candidate environments and frameworks:
- Isaac Lab — https://github.com/isaac-sim/IsaacLab
- MuJoCo — https://github.com/google-deepmind/mujoco
- MuJoCo Playground — https://github.com/google-deepmind/mujoco_playground
- Genesis — https://github.com/Genesis-Embodied-AI/Genesis
- Gymnasium — https://github.com/Farama-Foundation/Gymnasium
- Gymnasium Robotics — https://github.com/Farama-Foundation/Gymnasium-Robotics
- robosuite — https://github.com/ARISE-Initiative/robosuite
- ManiSkill — https://github.com/haosulab/ManiSkill

### 3. Imitation and demonstration learning
- LeRobot — https://github.com/huggingface/lerobot
- robomimic — https://github.com/ARISE-Initiative/robomimic
- OpenPI — https://github.com/Physical-Intelligence/openpi
- Octo — https://github.com/octo-models/octo

Check checkpoint licenses, robot compatibility, action representation, observation normalization, dataset consent and redistribution terms independently from code.

## Experiment definition

Each experiment must specify:
- robot model revision and simulator build;
- task, environment and initial-state distribution;
- observation/action spaces and coordinate frames;
- controller frequency, action repeat and latency;
- reward terms and their units;
- termination and fall-detection criteria;
- training algorithm, seed, compute hardware and runtime;
- number of training steps and evaluation episodes;
- domain randomization ranges and rationale;
- baseline and ablation comparisons.

## Locomotion evaluation metrics

- task completion and distance;
- falls, recovery events and near-fall events;
- energy per distance and peak/average power;
- joint torque, speed and thermal utilization;
- foot slip, impact and contact stability;
- tracking error and disturbance recovery;
- sensitivity to payload, friction, slope and sensor noise;
- inference latency and missed control deadlines.

Do not compare policies only by reward. Publish per-metric distributions and confidence intervals over multiple seeds.

## Sim-to-real discipline

1. Calibrate inertial, friction, actuator and sensor parameters from measurements.
2. Randomize only uncertain parameters and document the distribution.
3. Train and evaluate on separate random seeds and held-out terrain.
4. Test policy robustness in simulation with sensor/actuator faults.
5. Run hardware-in-the-loop with power-limited actuator models.
6. Use a safety supervisor that can reject policy commands.
7. Begin physical trials with restrained, low-energy, supervised tests and predefined abort conditions.
8. Compare measured hardware behavior against the twin; update parameters only with traceable evidence.

A simulation win is not evidence of safe or reliable physical locomotion.
