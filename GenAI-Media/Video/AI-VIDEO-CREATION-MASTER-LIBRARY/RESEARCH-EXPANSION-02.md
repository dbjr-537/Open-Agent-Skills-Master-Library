# Video AI Library — Research Expansion 02

Research snapshot: 2026-12-09. This is a discovery and acquisition queue, not a claim that upstream projects have been mirrored.

## Newly prioritized model families

| Project | Scope | Official/discovery URL | Handling |
|---|---|---|---|
| Wan 2.2 | T2V, I2V, TI2V, speech/video and animation variants | https://github.com/Wan-Video/Wan2.1 | Verify each checkpoint, release and license; prioritize official Wan-Video organization |
| LTX-2.x / LTX-2.5 | Audio-video generation, video generation and editing | https://github.com/Lightricks/LTX-Video | Community license; review revenue and usage terms before use |
| LongCat-Video | Video generation and longer-form research | https://github.com/meituan-longcat/LongCat-Video | Verify official repository, exact weights and MIT terms |
| HunyuanVideo 1.5 | Text/image-to-video and related pipelines | https://github.com/Tencent-Hunyuan | Community license; check territorial and usage clauses |
| MiniMax H3 | Open-weight audio/video generation | https://github.com/MiniMax-AI | Restricted community license; not equivalent to OSI open source; territory and revenue terms require review |
| Kandinsky Video | Video generation research family | https://github.com/ai-forever | Discover exact repository/checkpoint and current availability before importing |
| SkyReels V2 / V3 | Video generation, reference and avatar workflows | https://github.com/SkyworkAI | Verify variant-specific license and weight availability |
| Step-Video-T2V | Text-to-video generation | https://github.com/stepfun-ai/Step-Video-T2V | Verify code/weights terms |
| Cosmos Predict | World/video prediction and generation research | https://github.com/NVIDIA/Cosmos | Check model-specific license and use restrictions |
| FramePack | Efficient video generation workflows | https://github.com/lllyasviel/FramePack | Verify repository status, dependencies and license |

## New functional collections

### 1. Long-form, multi-shot and story continuity
- Long-video generation and extension
- Shot planning, scene continuity and character consistency
- Reference image/video conditioning
- Keyframe and first/last-frame control
- Multi-scene narrative planning and storyboard-to-video
- Temporal consistency evaluation

### 2. Native audio-video generation
- Joint speech, sound effects, ambience and video generation
- Audio-conditioned video and speech-to-video
- Dialogue timing, lip synchronization and dubbing
- Music-to-video and beat-synchronized editing
- Audio separation, transcription and alignment

### 3. Video editing and intelligent post-production
- Text-instruction video editing and video-to-video transformation
- Object removal, inpainting and background replacement
- Automatic cuts, scene detection and highlights
- Rotoscoping, segmentation, tracking and masking
- Stabilization, denoising, deinterlacing and color correction
- Subtitle generation, translation and caption styling

### 4. Motion and 3D
- Human/object motion capture and retargeting
- Pose estimation and action recognition
- NeRF, Gaussian splatting and scene reconstruction
- Camera motion estimation and trajectory control
- 3D asset generation and animation-to-video

### 5. Production software and infrastructure
- ComfyUI video nodes and reusable workflow graphs
- FFmpeg filters, encoders and batch transcode pipelines
- Blender animation/render automation
- OpenTimelineIO timeline interchange
- Rendering queues, GPU orchestration and job schedulers
- Media asset management, metadata and provenance

### 6. Agents, skills, plugins and APIs
- Scriptwriting and storyboard agents
- Prompt optimization and shot-list generation
- Video-generation orchestration agents
- Quality-control and evaluation agents
- Editing assistants and timeline automation
- MCP servers, ComfyUI custom nodes and editor plugins
- SDKs, inference servers, deployment templates and REST APIs

## License and availability classification

Use these separate labels in all records:
- OPEN_SOURCE: code under an OSI-approved license.
- OPEN_WEIGHTS: model weights available under a model-specific license; review restrictions.
- FREE_HOSTED: free tier/API, but no redistributable source or weights.
- RESEARCH_ONLY: research or non-commercial restriction.
- SOURCE_AVAILABLE: source visible but not necessarily open-source.
- RESTRICTED: territory, revenue, field-of-use, or other material restrictions.
- UNKNOWN: license or provenance not yet verified; do not import weights.

## Import manifest template

Each upstream project gets its own folder and a PROJECT-RECORD.md containing:
- project name, canonical URL, maintainer and upstream repository
- release/tag/commit SHA, retrieval date and source archive checksum
- code license, weights license, dataset license and commercial-use decision
- model cards, papers, citations, attribution and safety documentation
- hardware, VRAM, storage, runtime, dependency and install requirements
- upstream directory tree and import method
- import status and destination commit SHA
- known issues, security review and test results

## Research sources

- Open video model comparison and license survey: https://windpaint.ai/blog/best-open-source-video-models
- Open model license comparison: https://imaginode.ai/en/blog/best-open-source-ai-video-models
- ComfyUI ecosystem and supported video workflows: https://github.com/comfyanonymous/ComfyUI
- Video research discovery index: https://github.com/DU8866-nice/awesome-ai-drama

Secondary comparison articles are leads only. Before copying or deploying a project, verify its own upstream license files, model cards and release records.

## Acquisition status

Research expansion recorded. No third-party repository contents or model checkpoints have been cloned into this directory by this commit. Import work must use actual upstream source retrieval and preserve the original repository structure.