# Video AI Library — Workflows, Tools, Datasets & Evaluation

**Snapshot:** 2026-12-10. This is a curated discovery/import plan. Upstream links do not mean the projects have already been downloaded or tested.

## Production automation and agent-driven video

| Project | Purpose | Upstream |
|---|---|---|
| HyperFrames | Deterministic HTML/CSS-to-MP4 production for AI agents and people | https://github.com/heygen-com/hyperframes |
| MoneyPrinterTurbo | Automated short-video creation pipeline | https://github.com/harry0703/MoneyPrinterTurbo |
| Pixelle-Video | Script, voice, footage and assembly automation | https://github.com/AUTOMATIC1111/Pixelle-Video |
| Remotion | Programmatic React video rendering | https://github.com/remotion-dev/remotion |
| Motion Canvas | Code-driven animation and explainer videos | https://github.com/motion-canvas/motion-canvas |
| OpenMontage | Agent-oriented video production studio | https://github.com/OpenMontageInc/OpenMontage |
| rea-video | Shot-by-shot video analysis and recreation planning | https://github.com/JuneYaooo/rea-video |
| Manim Community | Mathematical and technical animation | https://github.com/ManimCommunity/manim |

**License review:** Remotion is source-available with its own license; do not classify it as OSI open source. Verify each project's current license, dependencies, external service requirements and redistribution terms before import.

## ComfyUI video workflows and extensions

| Project | Purpose | Upstream |
|---|---|---|
| ComfyUI | Node-based generative media workflow engine | https://github.com/comfyanonymous/ComfyUI |
| ComfyUI-VideoHelperSuite | Video load, combine, preview and save nodes | https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite |
| ComfyUI-AnimateDiff-Evolved | Animation workflow nodes | https://github.com/Kosinkadink/ComfyUI-AnimateDiff-Evolved |
| ComfyUI-Manager | Custom-node/workflow management | https://github.com/ltdrdata/ComfyUI-Manager |
| ComfyUI-LTXVideo | LTX video integration | https://github.com/Lightricks/ComfyUI-LTXVideo |
| Diffusers | Model inference pipelines | https://github.com/huggingface/diffusers |
| Transformers | Multimodal/video model tooling | https://github.com/huggingface/transformers |

## Media processing and editorial automation

| Project | Purpose | Upstream |
|---|---|---|
| FFmpeg | Encode, decode, filter, mux and transcode | https://github.com/FFmpeg/FFmpeg |
| PyAV | Python bindings for FFmpeg | https://github.com/PyAV-Org/PyAV |
| GStreamer | Media pipeline framework | https://gitlab.freedesktop.org/gstreamer/gstreamer |
| OpenTimelineIO | Editorial timeline interchange | https://github.com/AcademySoftwareFoundation/OpenTimelineIO |
| MoviePy | Python video editing/compositing | https://github.com/Zulko/moviepy |
| PySceneDetect | Scene-boundary detection | https://github.com/Breakthrough/PySceneDetect |
| VapourSynth | Video processing framework | https://github.com/vapoursynth/vapoursynth |
| OpenCV | Video I/O and computer vision | https://github.com/opencv/opencv |

## Segmentation, tracking and video understanding

| Project | Purpose | Upstream |
|---|---|---|
| SAM 2 | Promptable image/video segmentation and tracking | https://github.com/facebookresearch/sam2 |
| Grounding DINO | Text-prompted object detection | https://github.com/IDEA-Research/GroundingDINO |
| Track-Anything | Interactive video tracking/segmentation | https://github.com/gaomingqi/Track-Anything |
| XMem | Long-term video object segmentation | https://github.com/hkchengrex/XMem |
| DeAOT | Video object segmentation | https://github.com/yoxu515/aot-benchmark |
| Ultralytics | Detection, tracking and segmentation | https://github.com/ultralytics/ultralytics |
| MMTracking | Video perception and tracking toolbox | https://github.com/open-mmlab/mmtracking |
| InternVideo | Video understanding foundation models | https://github.com/OpenGVLab/InternVideo |
| VideoMAE | Video representation learning | https://github.com/MCG-NJU/VideoMAE |

## Restoration and enhancement

| Project | Purpose | Upstream |
|---|---|---|
| Real-ESRGAN | Frame enhancement/restoration | https://github.com/xinntao/Real-ESRGAN |
| BasicVSR++ | Video restoration and super-resolution | https://github.com/ckkelvinchan/BasicVSR_Pytorch |
| VRT | Video restoration transformer | https://github.com/JingyunLiang/VRT |
| RVRT | Video restoration transformer | https://github.com/JingyunLiang/RVRT |
| RIFE | Frame interpolation | https://github.com/hzwer/ECCV2022-RIFE |
| FILM | Frame interpolation | https://github.com/google-research/frame-interpolation |
| ProPainter | Video inpainting | https://github.com/sczhou/ProPainter |

## Audio and speech for video

| Project | Purpose | Upstream |
|---|---|---|
| Whisper | Speech recognition/transcription | https://github.com/openai/whisper |
| WhisperX | Word timestamps and alignment | https://github.com/m-bain/whisperX |
| Demucs | Audio source separation | https://github.com/facebookresearch/demucs |
| AudioCraft | Audio generation research/tools | https://github.com/facebookresearch/audiocraft |
| Piper | Local text-to-speech | https://github.com/rhasspy/piper |
| Coqui TTS | Text-to-speech toolkit | https://github.com/coqui-ai/TTS |

Voice cloning and likeness-driven systems require explicit permission and disclosure.

## Datasets and benchmarks

| Resource | Purpose | URL |
|---|---|---|
| WebVid | Video-text research dataset | https://github.com/m-bain/webvid |
| HD-VILA-100M | Video-language dataset | https://github.com/microsoft/XPretrain |
| ActivityNet | Activity understanding | http://activity-net.org/ |
| Kinetics | Human action recognition | https://github.com/cvdfoundation/kinetics-dataset |
| YouCook2 | Instructional video understanding | https://github.com/antoine77340/video_feature_extractor |
| UCF101 | Action recognition | https://www.crcv.ucf.edu/data/UCF101.php |
| DAVIS | Video object segmentation | https://davischallenge.org/ |
| VBench | Video generation evaluation | https://github.com/Vchitect/VBench |
| EvalCrafter | Video generation evaluation | https://github.com/EvalCrafter/EvalCrafter |

Dataset availability does not imply redistribution or training rights. Record dataset terms, provenance, consent and allowed uses.

## Learning and technical documentation

- Blender manual: https://docs.blender.org/manual/
- FFmpeg documentation: https://ffmpeg.org/documentation.html
- ComfyUI documentation: https://docs.comfy.org/
- Diffusers documentation: https://huggingface.co/docs/diffusers/
- OpenCV documentation: https://docs.opencv.org/
- OpenTimelineIO documentation: https://opentimelineio.readthedocs.io/
- Papers With Code video generation: https://paperswithcode.com/task/video-generation
- arXiv video-generation research: https://arxiv.org/search/?query=video+generation&searchtype=all

## Model and workflow evaluation record

Record prompt, seed, model revision, scheduler, resolution, FPS, duration, conditioning assets and rights, hardware/VRAM, runtime, output checksum, human review, prompt adherence, temporal consistency, motion quality, audio sync, artifact rate, reproducibility, safety and license status.

## Import procedure

1. Confirm official upstream source and maintainer.
2. Pin a release or commit SHA.
3. Inspect code, model and dataset licenses independently.
4. Preserve source layout, notices and attribution when redistribution permits.
5. Store model-weight hashes and official download instructions; mirror weights only when explicitly permitted.
6. Scan dependencies and install scripts; test in an isolated environment.
7. Record import state: candidate, reviewed, downloaded, imported, tested or blocked.

## Acquisition status

This commit adds a curated catalog and import checklist only. It does not copy third-party repositories, datasets or model checkpoints.
