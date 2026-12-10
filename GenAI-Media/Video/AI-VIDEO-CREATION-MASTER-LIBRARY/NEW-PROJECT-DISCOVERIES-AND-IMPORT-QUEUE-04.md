# New Video Project Discoveries and Import Queue

**Research date:** 2026-12-10. This file records candidates and official upstream references. Listing a project does not mean it has been downloaded or tested.

## Newly surfaced production projects

| Project | What it adds | Upstream | Initial handling |
|---|---|---|---|
| HyperFrames | Agent-friendly HTML/CSS/animation-to-video rendering | https://github.com/heygen-com/hyperframes | High priority; verify Apache-2.0 at pinned revision |
| rea-video | Shot-by-shot analysis of captions, editing rhythm, audio and recreation plans | https://github.com/JuneYaooo/rea-video | Inspect license and model/API dependencies |
| stickman-video-director | Script/topic-to-animated-video workflow | https://github.com/kaomei/stickman-video-director | Verify license and included assets |
| OpenMontage | Agent-oriented video production studio | https://github.com/OpenMontageInc/OpenMontage | Verify license and integrations |
| Pixelle-Video | Automated short-video generation and assembly | https://github.com/ATH-MaaS/Pixelle-Video | Verify exact upstream and license |
| Manim Community | Mathematical and technical animation | https://github.com/ManimCommunity/manim | High priority; inspect license and dependencies |
| Motion Canvas | Code-driven animated explainers | https://github.com/motion-canvas/motion-canvas | Inspect license and dependencies |

Discovery sources:
- https://github.com/ZanePoe/awesome_ai_video_creation
- https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen
- https://github.com/topics/video-generation

## Import priority queue

### Tier A — Source code first
1. HyperFrames — code-driven video production and agent automation.
2. ComfyUI-VideoHelperSuite — video I/O nodes.
3. ComfyUI-AnimateDiff-Evolved — animation workflow support.
4. ComfyUI-LTXVideo — LTX integration.
5. Manim Community — reproducible technical animation.
6. Motion Canvas — programmatic motion graphics.
7. PySceneDetect — scene segmentation and editing automation.
8. OpenTimelineIO — timeline interchange and production pipelines.

### Tier B — Model inference code and separate weight review
1. Wan2.1 / Wan2.2.
2. HunyuanVideo / HunyuanVideo-I2V.
3. LTX-Video.
4. CogVideoX.
5. Mochi.
6. Open-Sora.
7. SkyReels and FramePack.
8. VideoCrafter and DynamiCrafter.

Confirm checkpoint-specific terms, geographic restrictions, commercial-use restrictions and redistribution permissions before copying weights.

### Tier C — Dataset and evaluation
1. VBench and EvalCrafter evaluation code.
2. DAVIS and UCF101 access records.
3. ActivityNet and Kinetics access records.
4. WebVid and HD-VILA access records.
5. Audio/video synchronization and speech-alignment benchmarks.

Do not mirror datasets until redistribution and intended-use terms are reviewed.

## Standard project import record
- Canonical upstream URL and owner.
- Release tag and exact commit SHA.
- Import date and destination path.
- Code license and license file path.
- Model-weight license and official download URL, if applicable.
- Dataset terms and provenance, if applicable.
- Dependencies, runtime requirements and GPU/VRAM guidance.
- Security review and known install-time network activity.
- Build/test commands and actual test outcome.
- Attribution and modifications.
- Status: candidate / reviewed / downloaded / imported / tested / blocked.

## Import integrity rules
- Preserve upstream directory layout and copyright/license notices.
- Do not copy Git internals into the destination; retain exact source commit in metadata.
- Do not run untrusted setup scripts during acquisition.
- Exclude secrets, credentials, caches, private data and environment files.
- Keep large model weights and datasets outside ordinary Git history unless permitted and storage is suitable.
- Never replace an upstream license with a more permissive local license.
- Keep commercial hosted services and paid APIs in a separate integrations directory.

## Status
This is a research and import-priority document. No third-party source tree or model checkpoint was imported by this commit.