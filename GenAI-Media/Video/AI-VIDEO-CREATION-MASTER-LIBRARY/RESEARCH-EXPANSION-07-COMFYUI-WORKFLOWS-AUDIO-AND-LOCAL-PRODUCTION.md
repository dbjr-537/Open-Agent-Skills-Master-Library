# Research Expansion 07 — ComfyUI Workflows, Audio, and Local Production

**Status:** research catalog and intake queue; not a claim that these upstream repositories have been imported.  
**Research date:** 2026-12-10  
**Parent library:** `GenAI-Media/Video/AI-VIDEO-CREATION-MASTER-LIBRARY`

## Scope

This batch adds practical, reproducible production references for ComfyUI video generation/editing, portable workflow collections, speech/TTS, music generation, and localization/dubbing. A workflow JSON is not a complete runnable package: custom nodes, model checkpoints, VAEs, LoRAs, fonts, codecs, and provider accounts may have separate licenses and download requirements.

## 1. ComfyUI native video workflow foundation

### Comfy-Org/workflow_templates
- Upstream: https://github.com/Comfy-Org/workflow_templates
- Reference: https://github.com/Comfy-Org/workflow_templates/blob/main/site/knowledge/concepts/video-generation.md
- Role: official ComfyUI workflow/template and documentation reference.
- Documented node pattern: model-specific loader → empty video latent → sampler → VAE decode → Video Helper Suite combine/export.
- Models mentioned in the documentation include Wan and HunyuanVideo; LTX-specific latent and loader nodes are also documented.
- Intake: import the documentation and only the individual workflow JSON files after checking their metadata and required node packs. Do not assume a workflow JSON bundles weights.

### Lightricks/ComfyUI-LTXVideo
- Upstream: https://github.com/Lightricks/ComfyUI-LTXVideo
- Role: extra ComfyUI nodes and workflows for LTX video models.
- Current repository page describes LTX-2 as available in ComfyUI core and positions this repository as additional nodes/workflows.
- Hardware note from the upstream page: listed workflow prerequisites include a CUDA-capable GPU with 32 GB+ VRAM and 100 GB+ free storage. Treat this as the upstream's stated workflow requirement, not a universal minimum for every LTX workflow.
- Intake: source code/workflow JSON may be considered separately from model weights. Verify exact license and pinned commit before snapshotting.

### Vidia-Tools/Vidia-Open-Workflows
- Upstream: https://github.com/Vidia-Tools/Vidia-Open-Workflows
- Role: ComfyUI video-generation and editing workflows, including Wan-guided pose/depth paths, LTX paths, segmentation/rotoscoping, frame interpolation, and enhancement.
- License label reported by repository: FSL-1.1-Apache-2.0.
- Classification: source-available with delayed Apache-2.0 conversion terms; do not label it OSI-open-source or treat it as Apache-2.0 today without reading the exact FSL terms.
- Compatibility note: upstream explicitly distinguishes local-only workflows from Comfy Cloud-compatible ones and documents missing cloud nodes/models.
- Intake: catalog first; import only after legal review of FSL conditions and dependency licenses.

### Cseti/ComfyUI-Workflows → Hugging Face dataset
- Legacy repository: https://github.com/cseti007/ComfyUI-Workflows
- Current collection: https://huggingface.co/datasets/Cseti/ComfyUI-Workflows
- Role: practical workflow examples for LTX, Wan 2.2, VACE, HunyuanVideo, upscaling, detail passes, and video editing.
- Maintenance note: legacy GitHub README says new updates moved to Hugging Face. Prefer the dataset as the active discovery location; don't mirror the legacy repo as current without checking its state.
- Intake: save workflow metadata and exact file links; check dataset card/license and all model/node dependencies before copying JSON files.

### chaLords/ComfyUI-Cine-con-IA
- Upstream: https://github.com/chaLords/ComfyUI-Cine-con-IA
- Role: cinematic ComfyUI custom nodes and workflow helpers. Current README describes a complete MiniMax H3 path and prompt-preparation tabs for LTX, Wan, HunyuanVideo, CogVideoX, and Mochi.
- Important boundary: the README says the nodes do not include ComfyUI itself or model/LoRA/VAE/interpolation weights. Model-specific prompt tabs are not equivalent to full model loaders or complete end-to-end pipelines.
- Validation note: the README describes some GPU render/quality/speed/VRAM testing as incomplete. Preserve those limitations in any future evaluation.
- Intake: verify license, dependency tree, and GPU validation before importing or recommending for production.

### pjazdzyk/sns-comfy-ui-workflows
- Upstream: https://github.com/pjazdzyk/sns-comfy-ui-workflows
- Role: tested ComfyUI workflows spanning LTX video with audio, Wan image-to-video, first/last-frame generation, lip-sync, motion transfer, and video finishing.
- Useful distinction: repository describes per-model license checks and provides hardware-specific timings; those timings are tied to the author's hardware and must not be generalized.
- Intake: candidate for a curated workflow subset after verifying each referenced checkpoint/LoRA license and all custom-node dependencies.

### Filmclusive/ComfyUI-workflows
- Upstream: https://github.com/Filmclusive/ComfyUI-workflows
- Role: workflow examples for LTX text-to-video with audio, single-image-to-video, and Wan VACE video generation/editing.
- Intake: workflow examples only; verify exact upstream license, required model revisions, and custom nodes before reuse.

## 2. Speech, voice, music, and dubbing candidates

These projects are candidates for the audio division and for video-production pipelines. Model weights and voice data can have terms different from source code.

| Project | Upstream | Intended role | Intake / rights notes |
|---|---|---|---|
| GPT-SoVITS | https://github.com/RVC-Boss/GPT-SoVITS | Few-shot voice conversion/TTS and multilingual speech workflows | Verify current code and model terms separately; only use voices with authorization. |
| VoxCPM | https://github.com/OpenBMB/VoxCPM | Multilingual TTS and voice design/cloning | Verify current code/weight licenses and permitted use of reference audio. |
| Chatterbox | https://github.com/resemble-ai/chatterbox | TTS and voice generation | Repository index reports MIT; verify canonical LICENSE and model terms before import. |
| CosyVoice | https://github.com/FunAudioLLM/CosyVoice | Multilingual speech generation, training, and deployment | Repository index reports Apache-2.0; verify the current LICENSE and model card. |
| YuE | https://github.com/multimodal-art-projection/YuE | Lyrics-to-song and music generation/editing | Important restriction: curated index reports Apache-2.0 code but CC BY-NC 4.0 model weights with additional permission language; do not assume commercial model use is permitted. |
| ACE-Step 1.5 | https://github.com/ace-step/ACE-Step-1.5 | Local music generation with vocals | Repository index reports MIT; verify exact source/weight terms and any dataset restrictions. |
| SoniTranslate | https://github.com/R3gm/SoniTranslate | Video translation and synchronized dubbing | Repository index reports Apache-2.0; verify current release, voice-provider terms, and timing behavior. |
| Pandrator | https://github.com/lukaszliniewicz/Pandrator | Local document/subtitle/video dubbing and audiobook workflow | Repository index reports MIT; verify current status and licenses of integrated voice models. |
| Auto-Synced-Translated-Dubs | https://github.com/ThioJoe/Auto-Synced-Translated-Dubs | Subtitle-based translation and synchronized dubbed audio | Repository index reports AGPL-3.0; assess copyleft obligations before hosted/commercial integration. |

## 3. Safety, consent, and production controls

1. **Voice and likeness consent:** use voice cloning, face reenactment, and lip-sync only with documented authorization from the depicted/speaking person or an appropriate rights holder. Do not treat publicly available audio as consent.
2. **Model/code separation:** record source-code license, model-weight license, training-data terms, and third-party asset licenses as separate fields.
3. **Commercial eligibility:** explicitly flag noncommercial, research-only, gated, dual-license, source-available, and hosted-service restrictions.
4. **No embedded secrets:** scan every snapshot before staging; reject any repository snapshot containing detected credentials, tokens, private keys, or real account secrets. Do not bypass GitHub push protection.
5. **No blind execution:** do not run upstream install scripts, nodes, custom Python modules, or downloaded models during intake. Review dependency manifests and source first.
6. **Reproducibility:** pin upstream commit SHA, workflow JSON checksum, ComfyUI version, custom-node commit SHAs, model revisions, and runtime configuration.
7. **Performance claims:** store the exact GPU, VRAM, precision, resolution, frame count, duration, and software versions alongside benchmark results.

## 4. Suggested library placement

- `12-Video-Editing-and-Post-Production-Software/ComfyUI/`
- `15-Audio-Voiceover-Dubbing-and-Sound-for-Video/TTS/`
- `15-Audio-Voiceover-Dubbing-and-Sound-for-Video/Music-Generation/`
- `15-Audio-Voiceover-Dubbing-and-Sound-for-Video/Translation-and-Dubbing/`
- `16-Workflows-Pipelines-and-Automation/ComfyUI-Video-Workflows/`
- `17-Agent-Skills-MCP-Plugins-and-Extensions/Video-Production-Skills/`
- `23-License-Security-and-Provenance-Records/Model-and-Voice-Rights/`

## 5. Intake priority

1. Official ComfyUI video templates and official LTX integration docs.
2. Small, self-contained workflow JSON examples with complete dependency manifests.
3. Speech/dubbing utilities with clear licenses and consent safeguards.
4. Audio/music models only after code and weight terms are verified independently.
5. Defer FSL, AGPL, noncommercial, and unclear-license projects for explicit review rather than silently treating them as unrestricted.

## Research references

- ComfyUI video generation concepts: https://github.com/Comfy-Org/workflow_templates/blob/main/site/knowledge/concepts/video-generation.md
- Vidia workflow collection and compatibility notes: https://github.com/Vidia-Tools/Vidia-Open-Workflows
- Cseti workflow collection: https://huggingface.co/datasets/Cseti/ComfyUI-Workflows
- LTX ComfyUI nodes: https://github.com/Lightricks/ComfyUI-LTXVideo
- Cine-con-IA nodes: https://github.com/chaLords/ComfyUI-Cine-con-IA
- Curated video/audio project index: https://github.com/token360-community/awesome-video-audio-hacks
- Creator video workflow index: https://github.com/sasateguh/awesome-ai-video-for-creators

**Import status:** no source snapshots from this research batch are claimed as imported by this document.
