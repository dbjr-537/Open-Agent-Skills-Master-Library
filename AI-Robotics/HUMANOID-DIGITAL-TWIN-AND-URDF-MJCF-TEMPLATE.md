# Humanoid Digital Twin and Robot Description Template

**Status:** Original engineering template, not a validated robot design.  
**Use:** Build a traceable simulation model before hardware fabrication or control deployment.

## 1. Model identity

- Robot/model name:
- Revision and source commit:
- Intended use: research / industrial handling / locomotion / manipulation
- Coordinate convention: right-handed; explicitly document base and world frames
- Units: SI (m, kg, s, rad, N, N·m)
- Model formats: URDF + Xacro for ROS integration; SDF for Gazebo worlds; MJCF for MuJoCo where needed
- Owner / reviewer / approval date:

## 2. Link and joint inventory

For every rigid link, record:
- Unique link name and parent joint
- Visual mesh path and license/provenance
- Collision geometry (prefer simple, conservative geometry)
- Mass and center of mass
- Full inertia tensor about the documented frame
- Material/contact parameters and uncertainty range

For every joint, record:
- Joint type and axis
- Parent and child frames
- Position, velocity and effort limits
- Continuous-operation and peak limits separately
- Backlash, compliance, friction and damping estimates
- Encoder resolution and zero-offset calibration
- Mechanical stops and independent safety limits

## 3. Humanoid subsystem register

| Subsystem | Minimum modeled properties | Validation evidence |
|---|---|---|
| Torso / pelvis | mass distribution, structural stiffness assumptions, frame transforms | CAD mass properties and balance check |
| Neck / head | joint range, camera/IMU frames, cable routing envelope | collision and cable-clearance review |
| Arms / hands | joint limits, payload, grasp geometry, torque limits | reach, collision and grasp tests |
| Legs / feet | joint limits, foot contact geometry, sole friction uncertainty | static balance and gait contact tests |
| Actuators | torque-speed curve, thermal derating, current limit, transmission ratio, compliance | supplier data plus bench characterization |
| Batteries | mass, location, voltage range, discharge limits, thermal model | electrical and thermal analysis |
| Sensors | frame, rate, latency, noise, bias, failure behavior | calibration and fault-injection test |
| Compute / networks | timing budget, watchdog, bus topology, fault isolation | latency and communication-loss tests |

## 4. Model-quality gates

- [ ] Total mass matches the CAD bill of materials within a declared tolerance.
- [ ] Center of mass and inertia are calculated from verified component properties.
- [ ] No zero/negative mass or invalid inertia values.
- [ ] Joint limits agree with mechanical drawings and hard stops.
- [ ] Collision meshes are closed or intentionally simplified and tested.
- [ ] Visual meshes and textures have recorded provenance and license.
- [ ] Frame names are unique and transform tree has no unintended cycles.
- [ ] Actuator torque-speed and thermal limits are not replaced by ideal torque sources.
- [ ] Foot-ground and hand-object contact parameters have uncertainty ranges.
- [ ] Simulation timestep, solver and contact settings are recorded.
- [ ] Model passes static pose, gravity, joint-limit and collision smoke tests.

## 5. Required model variants

Maintain separate, versioned variants:
1. **Kinematic model:** geometry and joint transforms for reachability and collision.
2. **Dynamic model:** masses, inertias, damping, friction and actuator models.
3. **Control model:** actuator bandwidth, delay, saturation and sensor effects.
4. **Safety model:** hard limits, emergency stop, watchdog and fault states.
5. **Reduced-order model:** only when justified for optimization or real-time control.

## 6. URDF/Xacro skeleton

```xml
<robot name="humanoid_template" xmlns:xacro="http://www.ros.org/wiki/xacro">
  <link name="base_link"/>
  <link name="pelvis"/>
  <joint name="base_to_pelvis" type="fixed">
    <parent link="base_link"/>
    <child link="pelvis"/>
    <origin xyz="0 0 0" rpy="0 0 0"/>
  </joint>
  <!-- Add links and joints only after mass, inertia and limits are known. -->
</robot>
```

This is intentionally incomplete. Do not simulate locomotion using placeholder inertias or arbitrary joint limits.

## 7. Model-to-hardware traceability

Every modeled parameter must link to one of:
- CAD calculation
- measured component mass / center of mass
- actuator datasheet
- bench test
- sensor calibration
- identified parameter with confidence interval
- explicitly marked engineering assumption

Record the source, revision, units, uncertainty and verification status. Never silently convert an assumption into a measured fact.
