# 19 — Engine dynamics, frequency, vibration and resonance

Research collection for rotating machinery, engines, turbomachinery, rotor-bearing systems, blade vibration, modal analysis, aeroelasticity, combustion-flow unsteadiness and test-data interpretation.

## Subject areas
- Rotor dynamics: critical speeds, whirl/orbit, gyroscopic coupling, imbalance, rub, bearing stiffness/damping and stability.
- Frequency/modal analysis: natural frequencies, mode shapes, eigenvalues, damping, frequency response, Campbell diagrams, order tracking, FFT/PSD and phase.
- Blade/disk dynamics: forced response, flutter, high-cycle fatigue, blade-row interaction, inlet distortion and aerodynamic damping.
- Combustion/flow unsteadiness: pressure oscillations, acoustic modes, turbulence, wakes, stall, surge and flow-structure coupling.
- Test/validation: strain gauges, accelerometers, proximity probes, pressure transducers, telemetry, sampling, aliasing, calibration and model correlation.

## Curated NASA records
1. [Lagrangian Dynamics of Turbomachinery Rotors — NTRS 20050162055](https://ntrs.nasa.gov/citations/20050162055). Gyroscopic loads, rotor rub, modal equations, whirl frequency and damping.
2. [Turbine Engine Stability with Rub Forces — NTRS 20040056136](https://ntrs.nasa.gov/citations/20040056136). Rotor stability and support stiffness.
3. [Stability/Instability Analysis of Rotating Machinery — NTRS 19870000200](https://ntrs.nasa.gov/citations/19870000200). Vibration growth/decay and stability metrics.
4. [Modal Analysis of Turborotors — NTRS 19780052785](https://ntrs.nasa.gov/citations/19780052785). Flexible rotor-bearing systems and resonance speeds.
5. [Unsteady Flowfield in a High-Pressure Turbine — NTRS 20050214750](https://ntrs.nasa.gov/citations/20050214750). Blade-row interaction and forced-response vibration.
6. [Dynamics of Rotating Multi-component Turbomachinery — NTRS 19930009237](https://ntrs.nasa.gov/citations/19930009237). Coupled blade, disk, shaft, bearing and casing dynamics.
7. [Limit Cycle Vibrations in Turbomachinery — NTRS 19920004890](https://ntrs.nasa.gov/citations/19920004890). Limit-cycle instability and subharmonic response.
8. [Aeroelastic Stability Computations for Turbomachinery — NTRS 20010070243](https://ntrs.nasa.gov/citations/20010070243). Unsteady flow, blade modal response and aerodynamic stability.
9. [Modal Aeroelastic Analysis of Turbomachinery Blading — NTRS 19910011825](https://ntrs.nasa.gov/citations/19910011825). Blade modes, unsteady aerodynamic forces and flutter.
10. [Turbomachinery Blade Vibration Modeling — NASA/TM-2025-0005209](https://ntrs.nasa.gov/api/citations/20250005209/downloads/TM-20250005209_final_060225.pdf?attachment=true). Natural frequencies, mode shapes, distorted inlet flow and high-cycle fatigue.

## Frequency-analysis workflow
1. Preserve raw time series, units, calibration, sample rate, anti-alias filtering, sensor position and operating state.
2. Inspect time histories for clipping, dropouts, transients and synchronization errors.
3. Use FFT/PSD for stationary segments; use order tracking/time-frequency methods when speed changes.
4. Compare peaks with shaft orders, blade/vane passing orders, structural modes and known forcing frequencies.
5. Use phase, coherence, orbit plots and operating-condition changes to distinguish forced response from self-excited instability.
6. Validate models against measured modal frequencies, damping and response amplitudes; retain uncertainty and boundary-condition assumptions.

A spectral peak alone does not identify its cause. Resonance assessment needs forcing mechanism, speed/load state, mode shape, damping, sensor placement and uncertainty. Do not infer safe operating limits from catalog summaries.

## Import and rights status
Indexes NASA NTRS records only. No PDFs, raw sensor files, simulation codes or engine blueprints copied. Review record-level rights; some records may contain journal or contractor material.