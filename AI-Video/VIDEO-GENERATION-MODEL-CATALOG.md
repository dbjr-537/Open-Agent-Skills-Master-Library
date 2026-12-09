# AI Video Generation Model Catalog

**Purpose:** Track openly available video-generation research, model code, weights, and inference projects. This is a discovery catalog, not a claim that any listed weights or source trees are imported.

## Text-to-video and image-to-video

| Project | Scope | Upstream | Rights / intake note |
|---|---|---|---|
| Wan 2.1 / Wan 2.2 | Text-to-video, image-to-video and related video tasks | https://github.com/Wan-Video/Wan2.2 | Check exact checkpoint and model-card terms; code and weights can have distinct terms |
| LTX-Video | Text/image-to-video and audio-visual generation | https://github.com/Lightricks/LTX-Video | Repository advertises Apache-2.0; verify each checkpoint |
| HunyuanVideo | Large-scale video generation | https://github.com/Tencent-Hunyuan/HunyuanVideo | Tencent community license; do not assume unrestricted commercial redistribution |
| Mochi | Text-to-video model and inference | https://github.com/genmoai/mochi | Apache-2.0 code listing; verify weight and dataset terms |
| Open-Sora | Video generation training and inference research | https://github.com/hpcaitech/Open-Sora | Apache-2.0 repository listing; inspect model/data assets separately |
| CogVideoX | Text/image-to-video | https://github.com/THUDM/CogVideo | Verify repository version and model-specific terms |
| SkyReels | Video generation and reference-conditioned methods | https://github.com/SkyworkAI/SkyReels-V2 | Check version-specific model cards and weights |
| Stable Video Diffusion | Image-to-video | https://github.com/Stability-AI/generative-models | Model-specific Stability AI license applies |
| AnimateDiff | Animation module for diffusion image models | https://github.com/guoyww/AnimateDiff | Verify code, base model and motion module terms independently |
| VideoCrafter | Text/image-to-video research | https://github.com/AILab-CVC/VideoCrafter | Inspect exact release and checkpoint license |
| DynamiCrafter | Animate still images | https://github.com/Doubiiu/DynamiCrafter | Check code and checkpoint terms |
| Open-Sora-Plan | Open video-generation research | https://github.com/PKU-YuanGroup/Open-Sora-Plan | Verify exact branch, checkpoints and data terms |
| Allegro | Text-to-video | https://github.com/rhymes-ai/Allegro | Confirm current model release and license before use |

## Acceleration, inference and deployment

- FastVideo — accelerated inference and post-training: https://github.com/hao-ai-lab/FastVideo (Apache-2.0 repository listing).
- ComfyUI — node-based local generation and workflow orchestration: https://github.com/comfyanonymous/ComfyUI.
- Hugging Face Diffusers — diffusion pipelines and model integration: https://github.com/huggingface/diffusers.
- stable-diffusion.cpp — C/C++ inference implementation: https://github.com/leejet/stable-diffusion.cpp.
- Wan2GP — low-VRAM video-generation interface: https://github.com/deepbeepmeep/Wan2GP; custom/community terms require review.

## Model intake record

For every model/checkpoint, record: canonical repository, model-card URL, exact revision and weight hash, architecture, parameter count, supported task, resolution, frame rate, duration, context/reference limits, VRAM/RAM, quantization, inference backend, license for code, license for weights, training-data disclosures, acceptable-use rules, known limitations, and tested hardware.

## Selection guidance

- Prototype with the smallest permitted checkpoint and short clips before planning production.
- Evaluate temporal consistency, identity consistency, motion plausibility, prompt adherence, text rendering, flicker, camera stability and audio synchronization separately.
- Treat hosted APIs, open code, open weights and OSI open-source software as distinct categories.
- Do not redistribute weights or datasets until their exact terms have been reviewed.
