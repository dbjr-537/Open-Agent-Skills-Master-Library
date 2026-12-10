# Hardware-in-the-Loop and Robotics Safety Validation

**Status:** Test-planning template; not a certification standard or substitute for a formal risk assessment.

## Test layers

| Layer | Test target | Example evidence |
|---|---|---|
| Unit / software-in-loop | controllers, estimators, state machines | automated tests, deterministic replay |
| Physics simulation | contact, collision, dynamics | parameter sweep, regression reports |
| Software-in-loop integration | ROS graph, timing, sensors, navigation | bag files, timing traces, fault injection |
| Hardware-in-loop | real controller/drive electronics with simulated plant | I/O timing, watchdog and safe-state report |
| Bench hardware | one actuator or sensor on guarded fixture | torque-speed, thermal, encoder, stop tests |
| Subsystem | arm, leg, hand or power subsystem | interface and fault-isolation report |
| Integrated robot | complete system under restricted conditions | signed test procedure and incident log |

## Safety functions to specify

- Emergency stop and safe torque-off behavior
- Independent joint and workspace limits
- Watchdogs for control loop and communications
- Power, current and temperature monitoring
- Fall detection and safe response
- Loss-of-localization / sensor disagreement behavior
- Network partition and stale-command rejection
- Manual recovery and lockout/tagout procedures
- Human detection and protective separation where applicable
- Safe startup, shutdown and restart after fault

## Fault-injection matrix

Test one fault at a time before combining faults:
- Encoder disconnected, frozen, noisy or offset
- IMU bias, saturation or dropped packets
- Camera / lidar loss or timestamp drift
- CAN / Ethernet latency, packet loss or bus-off
- Actuator saturation, thermal derating or overcurrent
- Battery undervoltage and sudden load changes
- Controller process crash or missed deadline
- Invalid command, stale command or malformed message
- Simulator reset / time jump / clock mismatch

For every test record: preconditions, fault injection method, expected safe state, measured response time, actual response, residual hazard, logs and approval.

## HIL acceptance criteria template

- No actuator command is accepted after command timeout.
- Independent stop path works with the main compute process halted.
- Control-loop deadline misses trigger defined degraded or safe behavior.
- Joint and workspace limits are enforced independently of the learned policy.
- Sensor faults are detected within a specified time budget.
- Restart requires explicit safe-state confirmation.
- All results are repeatable from pinned firmware, configuration and test data.

Numerical thresholds must be derived from the robot's hazard analysis, actuator capability, mechanical design and applicable standards; do not copy generic limits.

## Standards and regulatory discovery

Review the current editions and applicability of ISO 10218 (industrial robots), ISO 12100 (risk assessment), ISO 13849 / IEC 62061 (safety-related control systems), ISO 13482 (personal care robots, where applicable), IEC 60204-1 (electrical equipment of machines), and relevant regional requirements. Obtain licensed standards and qualified conformity assessment where needed; do not reproduce copyrighted standards text in this repository.

## Evidence retention

Keep test plan, hazard log, firmware and model hashes, calibration records, raw logs, test report, deviations, approvals and corrective actions under version control or controlled records storage. Exclude personal data and credentials from logs.
