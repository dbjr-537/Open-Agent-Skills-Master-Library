# Audio Model Evaluation Runbook

## Evaluation tracks

### ASR / speech recognition
- Word error rate (WER) and character error rate (CER).
- Language and accent stratification.
- Noise, reverberation, overlap and far-field robustness.
- Punctuation, timestamps and speaker attribution.
- Real-time factor, latency and memory.

### TTS / voice generation
- Intelligibility and pronunciation.
- Naturalness and prosody, using blinded human ratings.
- Speaker similarity only when the reference speaker consented.
- Emotion/style instruction adherence.
- Long-form stability, pauses and pronunciation consistency.
- Streaming latency, real-time factor and artifact rate.

### Diarization and voice activity detection
- Diarization error rate (DER), false alarm and missed speech.
- Speaker count and overlap handling.
- Turn-boundary accuracy and latency.
- Robustness to noise and channel changes.

### Music and sound generation
- Prompt adherence and structural coherence.
- Audio quality, clipping and artifacts.
- Musicality, arrangement and duration control.
- Stem separation quality and leakage.
- Human listening panel with documented rubric.
- Similarity / memorization review against protected reference recordings.

### Enhancement and separation
- SI-SDR / SDR where appropriate.
- PESQ, STOI or other task-appropriate metrics, with limitations documented.
- Residual artifacts, musical noise and transient preservation.
- Blind listening tests and source-specific quality review.

## Reproducibility record

- Model and exact revision:
- Runtime and version:
- Hardware:
- Dataset and release:
- License / consent approvals:
- Evaluation split:
- Sample rate / channel preprocessing:
- Prompt and decoding settings:
- Random seed:
- Duration / token / compute budget:
- Metrics and metric versions:
- Human review rubric:
- Results artifact and hash:

## Dataset leakage and fairness

Keep speaker identities separated across splits. Stratify by language, accent, gender presentation only where lawful and appropriate, recording environment, microphone, speaking style and duration. Avoid reporting one aggregate score that hides severe performance gaps. Do not infer sensitive traits from voice recordings.

## Safety and rights acceptance gate

- Input recording rights documented.
- Voice-cloning consent documented.
- No prohibited identity inference or re-identification.
- Model and dataset licenses approved for intended use.
- No deceptive impersonation or unapproved public-figure voice reproduction.
- Synthetic-audio disclosure and provenance enabled where appropriate.
- Untrusted audio processed in a constrained environment.

## Promotion gate

Promote a model only after quality, latency, cost, security, privacy, licensing and consent criteria all pass for the intended application. Retain a reproducible baseline and rollback option.
