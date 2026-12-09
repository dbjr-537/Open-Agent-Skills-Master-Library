# Video Model Evaluation Runbook

## Evaluation goals

Evaluate video generation and editing as separate capabilities. A visually attractive single frame does not establish temporal quality or production readiness.

## Test suites

1. **Prompt adherence:** objects, actions, setting, style, camera and negative constraints.
2. **Temporal coherence:** flicker, identity drift, geometry changes, object persistence and scene continuity.
3. **Motion quality:** physical plausibility, trajectories, contact, acceleration and camera movement.
4. **Image quality:** resolution, sharpness, compression, noise, color and artifacts.
5. **Video editing:** mask quality, temporal boundaries, inpainting consistency, background replacement and retake seams.
6. **Audio-visual quality:** lip-sync, speech timing, sound alignment, subtitle timing and loudness.
7. **Robustness:** prompt paraphrases, long prompts, unusual aspect ratios, different seeds and difficult motion.
8. **Efficiency:** peak VRAM/RAM, generation time, frames per second, power, storage and failure rate.
9. **Reproducibility:** fixed test inputs, model/checkpoint hashes, environment lockfiles, seed and render settings.
10. **Safety and rights:** authorized inputs, biometric consent, provenance, disclosure and dataset restrictions.

## Scorecard

Score each dimension from 1 (unusable) to 5 (production-ready), with evidence and example output references. Do not collapse all dimensions into one score without retaining the per-dimension results.

| Metric | Score (1-5) | Evidence / notes |
|---|---:|---|
| Prompt adherence | | |
| Temporal consistency | | |
| Motion plausibility | | |
| Visual quality | | |
| Editing boundary quality | | |
| Audio synchronization | | |
| Resource efficiency | | |
| Reproducibility | | |
| Safety / provenance controls | | |

## Benchmark protocol

- Use a fixed, documented prompt and clip set; keep a held-out evaluation set.
- Compare at matched resolution, duration, frame rate and hardware where possible.
- Run multiple seeds; report median and spread, not only the best sample.
- Record human-review rubric and reviewer disagreement.
- Check benchmark licenses and model/data leakage before publishing results.
- Retain failed outputs as well as successful outputs for regression testing.

## Release gate

A model or pipeline is eligible for production trial only after rights review, security review, reproducible installation, quality threshold approval, resource-budget validation, rollback plan and human sign-off.
