# 19 — Engine dynamics, frequency, vibration and resonance

A research collection for rotating machinery, engines, turbomachinery, rotor-bearing systems, blade vibration, modal analysis, aeroelasticity, combustion-flow unsteadiness and test-data interpretation.

## Subject directories

- **Rotor dynamics:** critical speeds, whirl/orbit, gyroscopic coupling, imbalance, rub, bearing stiffness/damping, shaft flexibility and stability boundaries.
- **Frequency and modal analysis:** natural frequencies, mode shapes, eigenvalues, damping, frequency response, Campbell diagrams, order tracking, FFT/spectral analysis and phase.
- **Blade and disk dynamics:** forced response, flutter, high-cycle fatigue, blade-row interaction, inlet distortion and aerodynamic damping.
- **Combustion and flow unsteadiness:** pressure oscillations, acoustic modes, turbulence, rotating/stationary wakes, stall, surge and flow-structure coupling.
- **Test and validation:** strain gauges, accelerometers, proximity probes, pressure transducers, telemetry, sampling, aliasing, calibration and model-to-test correlation.
- **System interactions:** rotor, bearings, casing, supports, seals, gears, fluid systems and controller dynamics.

## Curated NASA technical records

1. [Turbomachinery Application of Lagrangian Dynamics to the Motion of Continuous Discrete Rotors — NTRS 20050162055](https://ntrs.nasa.gov/citations/20050162055). Gyroscopic loads, rotor rub, modal equations, whirl frequency and damping.
2. [Turbine Engine Stability/Instability With Rub Forces Axisymmetric Rotor-Support Stiffness — NTRS 20040056136](https://ntrs.nasa.gov/citations/20040056136). Rotor stability with rub-induced destabilization and bearing/support stiffness.
3. [Stability/Instability Analysis of Rotating Machinery — NTRS 19870000200](https://ntrs.nasa.gov/citations/19870000200). Vibration-amplitude growth/decay and stability metrics for rotating machinery.
4. [Modal Analysis of Turborotors Using Planar Modes — NTRS 19780052785](https://ntrs.nasa.gov/citations/19780052785). Flexible rotor-bearing systems, gyroscopic coupling, resonance speed and amplification.
5. [Unsteady Flowfield in a High-Pressure Turbine Modeled by TURBO — NTRS 20050214750](https://ntrs.nasa.gov/citations/20050214750). Blade-row flow interaction and forced-response vibration validation.
6. [Dynamics of Rotating Multi-component Turbomachinery Systems — NTRS 19930009237](https://ntrs.nasa.gov/citations/19930009237). Coupled component structural dynamics across blades, disks, shafts, bearings and casing.
7. [Limit Cycle Vibrations in Turbomachinery — NTRS 19920004890](https://ntrs.nasa.gov/citations/19920004890). Limit-cycle instability and subharmonic response in rotor/turbopump systems.
8. [Aeroelastic Stability Computations for Turbomachinery — NTRS 20010070243](https://ntrs.nasa.gov/citations/20010070243). Unsteady Navier–Stokes, blade modal response and aerodynamic stability.
9. [A Modal Aeroelastic Analysis Scheme for Turbomachinery Blading — NTRS 19910011825](https://ntrs.nasa.gov/citations/19910011825). Blade modes, unsteady aerodynamic forces and flutter evaluation.
10. [NASA/TM-2025-0005209 — Turbomachinery Blade Vibration Modeling](https://ntrs.nasa.gov/api/citations/20250005209/downloads/TM-20250005209_final_060225.pdf?attachment=true). Modern modeling of natural frequencies, mode shapes, distorted inlet flow and high-cycle fatigue risk.

## Frequency-analysis workflow

1. Preserve raw sensor time series, units, calibration, sample rate, anti-alias filtering, sensor position and operating state.
2. Inspect time histories for clipping, dropouts, transients and synchronization errors.
3. Use FFT/PSD for stationary segments; use order tracking or time-frequency methods when rotational speed changes.
4. Compare measured peaks against shaft orders, blade/vane passing orders, structural modes and known forcing frequencies.
5. Use phase, coherence, orbit plots and operating-condition changes to distinguish forced response from self-excited instability.
6. Validate models against measured modal frequencies, damping and response amplitudes; retain uncertainty and boundary-condition assumptions.

## Safety and interpretation

A spectral peak alone does not identify its cause. Resonance assessment requires the forcing mechanism, speed/load state, mode shape, damping, sensor placement and uncertainty. Do not infer safe operating limits from a catalog summary; use validated engineering analysis and applicable standards.

## Import and rights status

This collection currently indexes NASA NTRS reports and source documents. No PDFs, raw sensor files, simulation codes or engine blueprints were copied in this batch. Check record-level rights before redistribution; several NTRS records may include journal or contractor material.