# Robotics CAD, Actuation and Sensor Engineering Catalog

**Status:** Research map and original checklist; no CAD, actuator firmware or safety-rated control code imported.

## CAD, mechanical design and simulation

- FreeCAD — parametric CAD and FEM workbench: https://github.com/FreeCAD/FreeCAD
- OpenSCAD — scriptable solid modeling: https://github.com/openscad/openscad
- CadQuery — Python parametric CAD: https://github.com/CadQuery/cadquery
- build123d — Python CAD construction: https://github.com/gumyr/build123d
- Open3D — 3D data processing: https://github.com/isl-org/Open3D
- Project Chrono — multiphysics and vehicle/robot dynamics: https://github.com/projectchrono/chrono
- Elmer FEM — multiphysics finite-element analysis: https://github.com/ElmerCSC/elmerfem
- CalculiX — finite-element analysis: http://www.calculix.de/

Check solver validation, element types, material models, boundary conditions, mesh convergence and commercial-use terms before relying on results.

## Actuation and transmission engineering

For each actuator candidate, collect:
- Continuous and peak torque, speed and torque-speed curve
- Gear ratio, efficiency, backlash, reflected inertia and compliance
- Motor constant, winding resistance, inductance and thermal time constants
- Continuous / peak current and voltage range
- Encoder type, resolution, absolute accuracy and failure modes
- Brake behavior, holding torque and power-loss state
- Cooling method and derating curve
- Mechanical interface, bearing loads and allowable duty cycle
- Datasheet revision and bench-test results

Candidate open tooling:
- ODrive: https://github.com/odriverobotics/ODrive
- SimpleFOC: https://github.com/simplefoc/Arduino-FOC
- moteus: https://github.com/mjbots/moteus
- ros2_control: https://github.com/ros-controls/ros2_control

These are software and controller leads, not proof that a particular motor/drive is safe or suitable. Inspect hardware revision, firmware license, electrical limits and safety architecture.

## Sensor and perception stack

- OpenCV: https://github.com/opencv/opencv
- Point Cloud Library: https://github.com/PointCloudLibrary/pcl
- Open3D: https://github.com/isl-org/Open3D
- AprilTag: https://github.com/AprilRobotics/apriltag
- RTAB-Map: https://github.com/introlab/rtabmap
- robot_localization: https://github.com/cra-ros-pkg/robot_localization
- GTSAM: https://github.com/borglab/gtsam
- Kalibr: https://github.com/ethz-asl/kalibr

Record sensor model, frame, calibration, exposure, rate, timestamp source, latency, noise, bias drift, operating range and failure behavior. Camera and lidar datasets require provenance and privacy review.

## Engineering review checklist

- [ ] Structural loads and safety factors are documented.
- [ ] Fatigue, impact, buckling and fastener retention are considered.
- [ ] Actuator thermal limits and duty cycles are modeled.
- [ ] Power distribution, fusing, isolation and emergency disconnect are reviewed.
- [ ] Cable flex, bend radius, strain relief and serviceability are checked.
- [ ] Sensor field of view and occlusion are checked across motion.
- [ ] Grounding, EMC and communication fault behavior are documented.
- [ ] Every software dependency and hardware asset has provenance and terms.
