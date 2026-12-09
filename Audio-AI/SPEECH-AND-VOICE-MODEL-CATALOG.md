# Speech and Voice AI Model Catalog

**Scope:** speech recognition, transcription, speech synthesis, voice conversion, speaker diarization, dubbing, speech translation and enhancement.

This is a discovery catalog. A model is not approved for redistribution or commercial use until its exact checkpoint, model card, code license, weight license, dataset terms and any voice-consent requirements are checked.

## Speech recognition (ASR / STT)

| Project / family | Upstream | Intake notes |
|---|---|---|
| Whisper | https://github.com/openai/whisper | Multilingual speech recognition and translation; check model-weight provenance and deployment requirements |
| faster-whisper | https://github.com/SYSTRAN/faster-whisper | CTranslate2 implementation; distinguish runtime license from downloaded model terms |
| whisper.cpp | https://github.com/ggml-org/whisper.cpp | C/C++ inference; check model conversion and quantized artifact provenance |
| NVIDIA NeMo | https://github.com/NVIDIA/NeMo | ASR, speech and conversational AI toolkit; review each model card and component license |
| Vosk | https://github.com/alphacep/vosk-api | Offline speech recognition toolkit; verify language model terms |
| sherpa-onnx | https://github.com/k2-fsa/sherpa-onnx | On-device/offline speech and audio toolkit; check each model's license |
| Qwen3-ASR | https://github.com/QwenLM/Qwen3-ASR | Multilingual ASR; inspect exact model cards and checkpoint terms |
| SeamlessM4T | https://github.com/facebookresearch/seamless_communication | Speech/text translation; model and dataset terms are release-specific |
| FunASR | https://github.com/modelscope/FunASR | Speech recognition and speech processing toolkit; verify model-specific rights |
| SpeechBrain | https://github.com/speechbrain/speechbrain | Research toolkit for ASR, speaker recognition and enhancement; inspect pretrained assets |

## Text-to-speech (TTS) and voice design

| Project / family | Upstream | Intake notes |
|---|---|---|
| Piper | https://github.com/rhasspy/piper | Local neural TTS; inspect each voice model's separate license and training data |
| Kokoro | https://huggingface.co/hexgrad/Kokoro-82M | Small TTS model; verify exact weight and voice terms |
| Coqui TTS / XTTS | https://github.com/coqui-ai/TTS | TTS toolkit and voice cloning; model-specific licenses and consent requirements apply |
| F5-TTS | https://github.com/SWivid/F5-TTS | Flow-matching TTS; verify model checkpoint and dataset terms |
| OpenVoice | https://github.com/myshell-ai/OpenVoice | Voice cloning and tone-color conversion; inspect model and voice-use terms |
| CosyVoice | https://github.com/FunAudioLLM/CosyVoice | Multilingual and instruction-guided TTS; verify release-specific licenses |
| Fish Speech | https://github.com/fishaudio/fish-speech | TTS and voice cloning; inspect current code/weight license and identity safeguards |
| Parler-TTS | https://github.com/huggingface/parler-tts | Descriptive control over generated speech; verify checkpoint terms |
| StyleTTS2 | https://github.com/yl4579/StyleTTS2 | Style-based speech synthesis; inspect pretrained model and dataset rights |
| Bark | https://github.com/suno-ai/bark | Generative audio and speech; verify current model license and voice constraints |
| MOSS-TTS | https://github.com/EpochME/moss-tts | Long-form, multi-speaker and streaming TTS; inspect exact model family terms |
| AuK | https://github.com/Tencent-Hunyuan/AuK | Speech generation/editing, enhancement and separation; code and weights have distinct terms to verify |

## Speaker and conversation tooling

- pyannote.audio: https://github.com/pyannote/pyannote-audio — diarization and speaker pipelines; pretrained models may require gated access or separate terms.
- WeSpeaker: https://github.com/wenet-e2e/wespeaker — speaker embeddings and recognition.
- Silero VAD: https://github.com/snakers4/silero-vad — voice activity detection.
- WebRTC VAD: https://webrtc.org/ — voice activity detection in real-time communications.
- WhisperX: https://github.com/m-bain/whisperX — word alignment and diarization integrations; check gated dependencies.

## Rights and consent checklist

- Verify the model's exact code license and weight license independently.
- Check whether the voice model is limited to research or non-commercial use.
- Confirm the right to use training/conditioning recordings and any voice likeness.
- Obtain explicit, documented consent before cloning or reproducing an identifiable person's voice.
- Do not create deceptive impersonations, fraud, fake endorsements or non-consensual intimate content.
- Label synthetic speech where appropriate; preserve provenance and generation metadata.
- Maintain opt-out, deletion and abuse-reporting procedures for voice data.
- Keep speaker identity data separate from raw audio and restrict access.

## Related guides

- [Audio and music generation catalog](AUDIO-MUSIC-GENERATION-CATALOG.md)
- [Audio processing and source separation catalog](AUDIO-PROCESSING-AND-SEPARATION-CATALOG.md)
- [Audio dataset provenance checklist](../Research-and-Science/AUDIO-DATASET-PROVENANCE.md)
- [Local audio pipeline template](../Audio-AI/LOCAL-AUDIO-PIPELINE-TEMPLATE.md)
- [Audio model evaluation runbook](../Research-and-Science/AUDIO-MODEL-EVALUATION-RUNBOOK.md)
