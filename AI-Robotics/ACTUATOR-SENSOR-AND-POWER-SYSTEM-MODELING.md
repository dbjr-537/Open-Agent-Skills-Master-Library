# Actuator, Sensor and Power-System Modeling

**Status:** Engineering checklist and model structure; not a substitute for vendor data or electrical design review.  
**Review date:** 2026-12-10

## Actuator model layers

For each actuator, maintain separate representations of:
1. command interface (position, velocity, torque/current);
2. motor electrical model (voltage, current, resistance, back-EMF);
3. motor torque-speed curve and thermal limits;
4. gearbox ratio, efficiency, backlash and compliance;
5. output torque, speed and mechanical travel;
6. drive/controller delay, saturation and fault states.

A simple simulation model may use a bounded torque source with first-order response and saturation, but label it as an approximation. Do not treat it as a validated motor model.

## Minimum actuator record

| Field | Required evidence |
|---|---|
| Continuous and peak torque | Vendor datasheet and duty-cycle conditions |
| Speed under load | Torque-speed curve, not no-load speed alone |
| Voltage/current | Bus range, peak and continuous current |
| Thermal limits | Winding, case and drive temperature limits |
| Gearbox | Ratio, efficiency, backlash, rated torque and life |
| Feedback | Encoder type, resolution, absolute/incremental, calibration |
| Dynamics | Delay, bandwidth, control modes and fault behavior |
| Mechanical | Mounting, shaft, bearing, stiffness and service limits |

## Sensor models

- IMU: bias, noise density, drift, saturation, axis alignment and timestamp.
- Encoder: quantization, wraparound, missed counts, zero offset and latency.
- Force/torque: range, cross-axis sensitivity, drift, overload and calibration.
- Foot contact: threshold hysteresis, false positives, terrain compliance.
- Camera/depth: exposure, rolling shutter, depth holes, lighting and calibration.
- Temperature/current/voltage: sensor accuracy, sample rate and fault behavior.

Inject faults deliberately in simulation. A sensor that never fails creates unrealistic controller confidence.

## Power-system model

Track battery voltage versus state of charge and load, internal resistance, current limits, thermal state, wiring losses, fuse/contactors, precharge, regeneration behavior and brownout behavior. Use measured pack and BMS specifications. Avoid inferring safe discharge or regenerative limits from nominal capacity.

## Test outputs

- peak/continuous torque utilization;
- speed and current margins;
- thermal rise under representative duty cycle;
- energy per task and regenerative energy;
- brownout and bus-voltage transients;
- actuator saturation and tracking error;
- sensor fault detection latency;
- safe-state behavior after loss of power or communications.

## Separation of concerns

Electrical protection, battery safety, mechanical strength and emergency stop require hardware-level design and test. Software simulation is supplementary evidence only.
