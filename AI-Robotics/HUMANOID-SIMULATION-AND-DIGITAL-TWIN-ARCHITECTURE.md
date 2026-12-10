# Humanoid Simulation and Digital-Twin Architecture

**Status:** Original engineering guide; conceptual reference, not a validated robot design.  
**Review date:** 2026-12-10

## Objective

Create a reproducible simulation environment for a human-scale biped before connecting any physical actuators. The digital twin is a test and development tool; it is not a safety-rated controller and cannot prove real-world safety by itself.

## Recommended layered architecture

1. **Mechanical source of truth**
   - CAD assembly with link frames, joint axes, masses, centers of mass, inertias, travel limits and collision geometry.
   - Versioned bill of materials and actuator/sensor datasheets.
   - Maintain explicit coordinate conventions and units.
2. **Robot description**
   - Generate URDF/Xacro for ROS 2 tooling.
   - Maintain simulator-native SDF or MJCF where required; record transformations and any non-equivalent features.
   - Validate joint topology, inertial tensors, collision meshes, mimic joints and transmissions.
3. **Physics simulation**
   - Model gravity, contact friction, restitution, joint damping, actuator limits, backlash/compliance where known, and ground/contact geometry.
   - Start with simple collision meshes; increase fidelity only where measurements justify it.
4. **Control and middleware**
   - ROS 2 nodes for state estimation, planning, diagnostics and supervisory control.
   - ros2_control controller manager with simulated hardware interfaces.
   - Separate high-rate motor current/torque loops from non-real-time planning and user interfaces.
5. **Perception and sensors**
   - IMU, joint encoders, force/torque sensing, foot contact, cameras, depth and lidar as applicable.
   - Inject timestamp offsets, noise, dropouts, bias, saturation and calibration error.
6. **Learning and optimization**
   - Train policies only in a bounded simulation environment with explicit reward terms, termination conditions and domain randomization.
   - Compare learned controllers against transparent baseline controllers.
7. **Validation and release**
   - Run deterministic regression tests, randomized robustness tests, SIL, then supervised HIL.
   - Store model revision, code revision, simulator version, random seed, logs and test outcome for every run.

## Humanoid model decomposition

Represent the body as a tree of rigid or compliant links connected by explicit joints. Typical groups include:
- pelvis/torso and spine;
- left/right hip, knee, ankle and foot chains;
- shoulder, elbow, wrist and hand chains;
- neck/head and sensor mast;
- battery and payload masses as explicit inertial bodies.

Do not choose joint count or actuator torque from a generic humanoid template. Derive each from the mechanical design, task envelope, worst-case posture, payload, speed, thermal duty cycle and stopping requirements.

## Required physical parameters

For every link and joint, track:
- mass, center of mass, inertia tensor and uncertainty;
- joint type, axis, hard/soft limits and zero reference;
- friction, damping, compliance and backlash assumptions;
- actuator continuous/peak torque, speed, current, voltage, thermal limits, gearbox ratio and efficiency;
- sensor range, resolution, noise, bias, latency, sampling rate and failure behavior;
- cable routing and collision envelopes.

Unknown values must be marked as assumptions and swept through sensitivity tests rather than hidden behind one nominal value.

## Digital-twin fidelity ladder

| Stage | Model fidelity | Exit criterion |
|---|---|---|
| A — Kinematic | Link frames, joint axes, limits, collision geometry | FK/IK and self-collision tests pass |
| B — Rigid-body | Mass, inertia, gravity, contacts | Static poses and energy behavior are plausible |
| C — Actuator | Torque/speed/current limits, delay, saturation | Controller remains stable under bounded actuator model |
| D — Sensor | Noise, bias, drift, latency, dropout | Estimator detects/handles injected faults |
| E — Environment | Floor friction, slope, obstacles, payloads | Robustness envelope measured |
| F — Hardware-correlated | Parameters calibrated from bench measurements | Simulation error quantified against real measurements |

## Humanoid-specific scenario suite

- Standing balance and controlled weight shift.
- Sit-to-stand and stand-to-sit with fall-safe termination.
- Foot lift, swing, landing and stance transition.
- Slow straight walking, turning and stopping.
- Push/recovery perturbations within a defined test envelope.
- Uneven ground and low-friction patches.
- Safe lifting and carrying with explicit payload limits.
- Arm motion while standing and while walking.
- Sensor dropout, encoder disagreement and actuator derating.
- Emergency stop and power-loss behavior modeled as faults, not merely UI buttons.

## Safety boundary

Simulation cannot validate structural strength, human interaction safety, battery containment, wiring integrity, thermal runaway protection, braking performance or safety-rated emergency stop hardware. Those require separate engineering analysis, bench testing and qualified review. Never connect a learned policy directly to hardware without an independent safety supervisor, hard limits, watchdogs, physical stop chain and staged commissioning.
