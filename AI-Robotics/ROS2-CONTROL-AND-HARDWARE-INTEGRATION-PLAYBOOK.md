# ROS 2 Control and Hardware Integration Playbook

**Status:** Architecture and integration guide; not a device-specific wiring instruction.  
**Review date:** 2026-12-10

## Component responsibilities

- ROS 2 graph: communication, lifecycle, parameters, actions and diagnostics.
- ros2_control controller manager: loads controllers and coordinates read/update/write cycles.
- Hardware component: exposes state interfaces and command interfaces for a physical device or simulator.
- Controller: maps target commands to joint-level commands.
- Drive firmware: performs fast inner current/velocity/torque loops and device protections.
- Safety controller: independent limits, watchdogs, interlocks and emergency-stop behavior.

Keep motion planning and high-level autonomy outside the hard real-time motor-control path.

## Interface contract

Define each joint with:
- stable joint name and mechanical axis;
- state interfaces actually measured (position, velocity, effort, temperature, fault flags);
- command interfaces actually supported (position, velocity, effort);
- units, sign convention, zero calibration and gear ratio;
- hard and software limits;
- timeout, stale-data and communication-loss behavior;
- controller update rate and measured end-to-end latency.

Never claim torque control if the actuator only accepts position commands. Never substitute estimated effort for measured torque without labeling it.

## Simulation-to-hardware migration

1. Freeze robot description and interface names.
2. Run controller manager against mock/simulated hardware.
3. Test command bounds, joint ordering, limit enforcement and state freshness.
4. Replace only the hardware plugin; retain controller and supervisor contracts.
5. Bench-test one actuator at a time with mechanical load safely constrained.
6. Validate encoder direction, zero, scale, limits, thermal telemetry and fault reporting.
7. Test communication loss, controller crash, stale state and watchdog timeout.
8. Integrate one joint group at a time; keep energy and speed limited.
9. Re-run regression suite after every firmware, controller or model change.

## HIL test matrix

| Test | Stimulus | Expected result |
|---|---|---|
| Command saturation | Request beyond configured range | Clamp/reject and log; never exceed hardware limit |
| State timeout | Stop state updates | Controller enters defined safe state |
| Bus interruption | Disconnect test communication path | Watchdog acts within validated timeout |
| Encoder fault | Inject stale or implausible reading | Fault is detected; unsafe motion inhibited |
| Thermal derating | Simulate or bench-verify temperature threshold | Output limit reduces according to device specification |
| Controller restart | Restart controller manager in test setup | No unintended motion on reactivation |
| E-stop chain | Activate independent stop circuit | Drives enter hardware-defined safe condition |
| Power-cycle | Remove and restore control power | No automatic motion before deliberate re-arm |

## Security and operations

- Authenticate remote command paths; do not expose raw motor-control topics to untrusted networks.
- Separate read-only telemetry from motion-capable command interfaces.
- Log operator identity, command source, model/firmware revision and safety state.
- Use signed firmware and pinned dependencies where supported.
- Do not store secrets in launch files, URDF, source control or bag files.
- Validate all commands at the final hardware boundary, not only in the UI.

## Source projects

- ros2_control: https://github.com/ros-controls/ros2_control
- ros2_controllers: https://github.com/ros-controls/ros2_controllers
- ROS 2: https://github.com/ros2/ros2
- micro-ROS: https://github.com/micro-ROS
- MoveIt 2: https://github.com/moveit/moveit2
- Gazebo: https://github.com/gazebosim/gz-sim
- MuJoCo: https://github.com/google-deepmind/mujoco

Each upstream source remains separately catalogued until its exact revision, license, dependencies and import permissions are verified.
