# Research Expansion 10 — Captions, Scene Detection & Video Quality Assurance

Research date: 2026-12-11. This is a research catalog only; no new source snapshots are claimed imported. Re-check upstream HEAD, LICENSE, model terms, bundled binaries and dependencies before import.

## 1. Captioning and subtitle production

| Project | Upstream | Capabilities | Rights notes | Status |
|---|---|---|---|---|
| Cut/Storm | https://github.com/vorniches/cutstorm | Self-hosted browser editor; Whisper/WhisperX; word alignment; silence removal; crop/trim; styled captions; FFmpeg export; SRT/VTT | Verify LICENSE and bundled dependencies; README describes local processing/no external API. | Research |
| Subtitle Edit | https://github.com/SubtitleEdit/subtitleedit | Cross-platform subtitles; Whisper variants and Qwen3 ASR; OCR; translation; waveform/spectrogram; shot-change detection; batch conversion | Verify current LICENSE and each speech/model engine's terms. | Research |
| CaptionSmith | https://github.com/ccharafeddine/CaptionSmith | On-device whisper.cpp; speaker labels; styled captions; batch processing; SRT/VTT/ASS and burn-in | GPL-3.0 per repo docs; FFmpeg/libx264, fonts, whisper.cpp and models have separate notices/terms. | Research |
| Cue | https://github.com/davidspivak2/cue | Local Whisper subtitles; word highlighting; GPU/CPU; burn-in; offline | GPL-3.0-only per README; check third-party notices and model terms. | Research |
| Transcribix | https://github.com/c0m3b4ck/transcribix | Offline transcription with multiple local ASR engines; SRT/ASS; burn-in; CUDA/CPU | README says Apache-2.0 for app; verify engines, weights and FFmpeg independently. | Research |
| CaptionForge | https://github.com/Bryandero98/captionforge | Local transcription/translation; styled and vertical-video captions; karaoke effects | Verify application license, translation models and fonts. | Research |

References: Subtitle Edit overview https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/overview.md ; speech-to-text docs https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/features/speech-to-text.md ; CaptionSmith https://github.com/ccharafeddine/CaptionSmith ; Cue https://github.com/davidspivak2/cue .

## 2. Scene detection

### PySceneDetect
- https://github.com/Breakthrough/PySceneDetect
- Python library and CLI for cut/transition detection, scene splitting and representative-frame extraction.
- Upstream repository identifies BSD-3-Clause. FFmpeg/mkvmerge dependencies apply to splitting.
- Candidate divisions: 09 Video Understanding; 16 Workflows; 22 Production Examples.
- Research candidate only; not imported here.

Use cases: scene boundaries for storyboard/edit planning; representative frames for visual review; timestamps for transcript alignment; flag abrupt cuts or suspicious black/frozen sections.

## 3. Perceptual quality measurement

### Netflix VMAF
- https://github.com/Netflix/vmaf
- Reference-based perceptual video-quality assessment; includes libvmaf and Python tooling, with VMAF, PSNR, SSIM and related metrics.
- License: BSD-2-Clause-Patent; review current LICENSE and patent notice before redistribution.
- Upstream announced VMAF v1 models in 2026 and an HDR VMAF v1 release in October 2026.
- Research candidate only; not imported here.

VMAF does not prove factual correctness, visual coherence, absence of unwanted objects, or compliance with a creative brief.

## 4. Proposed automated QA pipeline

1. **Input integrity:** hash, duration, dimensions, frame rate, streams and codecs.
2. **Scene map:** detect cuts and save timestamped representative frames.
3. **Transcript:** run an approved ASR engine; retain word/segment times and language confidence when available.
4. **Caption checks:** overlaps, reading speed, safe margins, missing text, speaker-label consistency and encoding.
5. **Audio checks:** clipping, silence, loudness, channel layout, sync drift and missing audio.
6. **Visual checks:** black/frozen frames, aspect ratio, crop/letterbox errors and corruption.
7. **Encode comparison:** use VMAF/PSNR/SSIM only when a valid reference and documented settings exist.
8. **Human approval:** subjective quality, identity/likeness, consent, rights, factual claims and publication.
9. **Evidence bundle:** tool/model versions, settings, hashes, QA reports, warnings and approval record.

## 5. Acceptance checks

- Decode successfully from start to finish.
- Duration within configured tolerance.
- Correct resolution, aspect ratio, frame rate and codec.
- Audio/video synchronization verified.
- Required captions present and inside safe margins.
- No unexpected black/frozen sections, missing frames or silent audio.
- Reference-based quality threshold passed when applicable.
- Human reviewer approves creative quality and rights/consent.
- Editable project, timeline, assets and export settings retained.

Thresholds are project-specific; do not invent a universal VMAF score or caption reading-speed limit.

## 6. Import and security rules

- Permissive application source does not automatically grant rights to redistribute model weights.
- Track app, model, dataset, font, FFmpeg build and binary licenses separately.
- Do not execute unknown installers, containers, scripts or binaries during cataloging.
- Secret-scan before staging; reject/quarantine flagged files. Never bypass GitHub protection.
- Process third-party platform videos only when rights and platform terms permit.
- Voice cloning, diarization and identity-related work require documented consent and authorization.

## 7. Import-review priority

1. PySceneDetect — focused scene utility; verify license/dependencies.
2. Subtitle Edit — broad subtitle/OCR/transcription; inspect engine/model terms.
3. Cut/Storm — promising all-local editor; verify license and dependency notices.
4. VMAF — QA component; review patent notice/build dependencies.
5. CaptionSmith and Cue — compare GPL obligations and bundled FFmpeg/model assets.

**Status:** Research-only. No source snapshot is claimed imported in this expansion.
