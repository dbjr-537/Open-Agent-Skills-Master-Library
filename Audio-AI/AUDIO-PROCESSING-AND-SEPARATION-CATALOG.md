# Audio Processing, Enhancement and Source Separation Catalog

## Separation and stem extraction

| Project | Upstream | Scope / caution |
|---|---|---|
| Demucs | https://github.com/facebookresearch/demucs | Music source separation; inspect model/checkpoint terms and maintenance |
| Ultimate Vocal Remover (UVR) | https://github.com/Anjok07/ultimatevocalremovergui | GUI for vocal/instrument separation models; each downloaded model may have separate terms |
| Audio Separator | https://github.com/nomadkaraoke/python-audio-separator | Python separation toolkit; verify individual model licenses |
| Open-Unmix | https://github.com/sigsep/open-unmix-pytorch | Music source separation research; check pretrained weights |
| BS-RoFormer / related architectures | https://github.com/TRvlvr/model_repo | Research implementations and checkpoints; verify exact source and weight license before use |

## Enhancement, restoration and conversion

- DeepFilterNet: https://github.com/Rikorose/DeepFilterNet — speech enhancement and noise suppression.
- RNNoise: https://github.com/xiph/rnnoise — noise suppression.
- Resemble Enhance: https://github.com/resemble-ai/resemble-enhance — speech enhancement and restoration.
- AudioSR: https://github.com/haoheliu/versatile_audio_super_resolution — audio super-resolution research lead; verify current canonical repo and terms.
- Vocos: https://github.com/gemelo-ai/vocos — neural vocoder.
- HiFi-GAN: https://github.com/jik876/hifi-gan — neural vocoder research.
- SoundFile: https://github.com/bastibe/python-soundfile — audio I/O.
- librosa: https://github.com/librosa/librosa — audio analysis and feature extraction.
- Essentia: https://github.com/MTG/essentia — audio and music analysis; review licensing and dependencies.
- FFmpeg: https://github.com/FFmpeg/FFmpeg — media processing; build configuration and codec licensing matter.

## Analysis and production utilities

- madmom: https://github.com/CPJKU/madmom — music information retrieval.
- Basic Pitch: https://github.com/spotify/basic-pitch — audio-to-MIDI transcription.
- CREPE: https://github.com/marl/crepe — pitch tracking.
- Vamp plugins: https://www.vamp-plugins.org/ — audio feature extraction plugin ecosystem.
- Audacity: https://github.com/audacity/audacity — audio editing; inspect bundled third-party components.
- Ardour: https://github.com/Ardour/ardour — digital audio workstation; review GPL and plugin ecosystem.
- REAPER: https://www.reaper.fm/ — commercial DAW, not an open-source project; listed as a commercial ecosystem reference only.

## Production pipeline stages

1. Decode and validate input media.
2. Preserve original source and calculate file hash.
3. Inspect sample rate, bit depth, channels, duration and clipping.
4. Run denoise / dereverb / de-clip only on a working copy.
5. Separate stems where permitted and retain source alignment.
6. Perform loudness, peak, phase and spectral analysis.
7. Apply edits and mix processing non-destructively.
8. Export to target delivery format and verify metadata.
9. Listen to beginning, middle, end and transitions; run automated quality checks.
10. Preserve project file, model revisions, settings and provenance.

## Safety and rights

Do not treat vocal isolation as permission to reuse a recording. Confirm rights to the input master and underlying composition, and preserve performer/voice consent where relevant. Keep original audio immutable and store processed versions as derived artifacts.
