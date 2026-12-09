# Video AI Library — Seed Catalog

**Snapshot:** 2026-12-09
**State of entries:** Research candidates only. No third-party source repository or model weights are represented as copied by this catalog.

## A. Video generation foundation models

| Project | Primary capability | Upstream |
|---|---|---|
| Wan 2.1 / Wan 2.2 | Text-to-video, image-to-video and related workflows | https://github.com/Wan-Video/Wan2.1 |
| HunyuanVideo | Text-to-video foundation model | https://github.com/Tencent-Hunyuan/HunyuanVideo |
| HunyuanVideo-I2V | Image-to-video | https://github.com/Tencent-Hunyuan/HunyuanVideo-I2V |
| CogVideoX | Text-to-video / image-to-video | https://github.com/THUDM/CogVideo |
| Open-Sora | Open video-generation research and training pipeline | https://github.com/hpcaitech/Open-Sora |
| Open-Sora-Plan | Open reproduction / training and inference | https://github.com/PKU-YuanGroup/Open-Sora-Plan |
| Mochi 1 | Text-to-video generation | https://github.com/genmoai/models |
| LTX-Video | Fast video generation and editing workflows | https://github.com/Lightricks/LTX-Video |
| Stable Video Diffusion | Image-to-video generation | https://github.com/Stability-AI/generative-models |
| SkyReels V2 | Video generation | https://github.com/SkyworkAI/SkyReels-V2 |
| Step-Video-T2V | Text-to-video | https://github.com/stepfun-ai/Step-Video-T2V |
| VideoCrafter | Text-to-video and image-to-video research | https://github.com/AILab-CVC/VideoCrafter |
| Allegro | Text-to-video | https://github.com/rhymes-ai/Allegro |
| DynamiCrafter | Animate images into videos | https://github.com/Doubiiu/DynamiCrafter |
| AnimateDiff | Motion modules for diffusion animation | https://github.com/guoyww/AnimateDiff |
| I2VGen-XL | Image-to-video | https://github.com/ali-vilab/i2vgen-xl |
| Latte | Latent diffusion transformer for video | https://github.com/Vchitect/Latte |
| SEINE | Video generation and transition research | https://github.com/Vchitect/SEINE |

License note: verify exact code, checkpoint/model, and dataset licenses for every version. Public weights do not automatically mean unrestricted commercial use.

## B. Consent-based avatar, portrait animation and speech synchronization

| Project | Capability | Upstream |
|---|---|---|
| LivePortrait | Portrait animation | https://github.com/KwaiVGI/LivePortrait |
| MuseTalk | Audio-driven talking-face animation | https://github.com/TMElyralab/MuseTalk |
| SadTalker | Audio-driven talking-head animation | https://github.com/OpenTalker/SadTalker |
| Wav2Lip | Lip synchronization research | https://github.com/Rudrabha/Wav2Lip |
| LiveTalking | Real-time digital human components | https://github.com/lipku/LiveTalking |

Use only with rights and informed consent for the depicted person; document synthetic-media disclosure and provenance.

## C. Video restoration, enhancement and temporal processing

| Project | Capability | Upstream |
|---|---|---|
| Real-ESRGAN | Frame restoration and upscaling for video workflows | https://github.com/xinntao/Real-ESRGAN |
| BasicVSR++ | Video super-resolution/restoration | https://github.com/ckkelvinchan/BasicVSR_Pytorch |
| RVRT | Video restoration transformer | https://github.com/JingyunLiang/RVRT |
| VRT | Video restoration transformer | https://github.com/JingyunLiang/VRT |
| RIFE | Frame interpolation | https://github.com/hzwer/ECCV2022-RIFE |
| FILM | Frame interpolation for large motion | https://github.com/google-research/frame-interpolation |
| ProPainter | Video inpainting / object removal research | https://github.com/sczhou/ProPainter |
| E2FGVI | Video inpainting | https://github.com/MCG-NKU/E2FGVI |

## D. Video production, editing, rendering and media infrastructure

| Project | Capability | Upstream |
|---|---|---|
| FFmpeg | Decode, encode, transcode, filter and mux | https://github.com/FFmpeg/FFmpeg |
| ComfyUI | Node-based generative-media workflows | https://github.com/comfyanonymous/ComfyUI |
| MoviePy | Python video editing and compositing | https://github.com/Zulko/moviepy |
| OpenShot | Desktop video editor | https://github.com/OpenShot/openshot-qt |
| Kdenlive | Non-linear video editor | https://invent.kde.org/multimedia/kdenlive |
| Shotcut | Cross-platform video editor | https://github.com/mltframework/shotcut |
| Blender | 3D, animation, compositing and video editing | https://projects.blender.org/blender/blender |
| Natron | Node-based compositing/VFX | https://github.com/NatronGitHub/Natron |
| OpenTimelineIO | Editorial timeline interchange | https://github.com/AcademySoftwareFoundation/OpenTimelineIO |
| Remotion | Programmatic video production with React | https://github.com/remotion-dev/remotion |
| Motion Canvas | Programmatic animation and motion graphics | https://github.com/motion-canvas/motion-canvas |
| HyperFrames | HTML/code-driven video creation and rendering | https://github.com/heygen-com/hyperframes |
| OpenCV | Computer vision and video processing | https://github.com/opencv/opencv |

Some projects have mixed or source-available licensing; review before commercial deployment.

## E. Video understanding, indexing, captioning and scene analysis

- Video-LLaVA — https://github.com/PKU-YuanGroup/Video-LLaVA
- VideoMAE — https://github.com/MCG-NJU/VideoMAE
- InternVideo — https://github.com/OpenGVLab/InternVideo
- PySceneDetect — https://github.com/Breakthrough/PySceneDetect
- OpenCV — https://github.com/opencv/opencv
- Whisper — https://github.com/openai/whisper (audio transcription for video workflows)

## F. Research indexes and discovery lists

- Awesome Craft VideoGen — https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen
- Awesome AI Video Creation — https://github.com/ZanePoe/awesome_ai_video_creation
- Awesome Video Toolkit — https://github.com/romanticamaj/awesome-video-toolkit
- ImagineClip Video Generation Guide — https://github.com/JeremyGDM/imagineclip-video-generation-guide
- Awesome AI Video for Creators — https://github.com/sasateguh/awesome-ai-video-for-creators

These are discovery indexes, not substitutes for upstream license review or project imports.

## G. Import queue and verification record

For every candidate, create a project record with canonical upstream URL; exact release tag or commit SHA and retrieval date; code, weight and dataset licenses; commercial-use status; hardware/runtime requirements; install instructions; model card, paper and citations; safety notes; dependencies, examples and checksums; import state; local path and import commit.

## H. Next research passes

1. Search official GitHub organizations and Hugging Face model cards for newer checkpoints and variants.
2. Search GitLab, Codeberg, university labs, papers-with-code, arXiv, Zenodo, and institutional software catalogs.
3. Expand video segmentation, tracking, rotoscoping, motion capture, 3D reconstruction, VFX, and video QA.
4. Find agent skills, MCP servers, ComfyUI nodes, plugins, extensions, workflow packs, templates, LoRAs, and training scripts.
5. Collect books, courses, technical manuals, papers, datasets, benchmarks, and reproducible examples.
6. Review every license and import eligible source projects individually; record blocked or non-redistributable resources without copying.