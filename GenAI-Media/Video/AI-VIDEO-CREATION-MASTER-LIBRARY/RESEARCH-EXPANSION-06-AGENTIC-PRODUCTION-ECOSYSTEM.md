# Video Production Ecosystem Expansion — Research Batch 06

Research date: 2026-12-10  
Destination: `GenAI-Media/Video/AI-VIDEO-CREATION-MASTER-LIBRARY/`  
Status: research catalog only; no third-party source snapshots are claimed by this document.

## Purpose

Expand the library beyond generative model repositories into complete, agent-operable production systems: research, scripting, storyboarding, asset management, generation, editing, captions, audio, rendering, quality assurance, and publishing.

## High-priority candidates

| Project | Candidate role | Upstream / discovery reference | License and import status |
|---|---|---|---|
| HyperFrames | HTML/CSS/JS to deterministic MP4; agent skills, CLI and Studio | https://github.com/heygen-com/hyperframes | Upstream README identifies Apache-2.0. Candidate for source snapshot; verify current commit and preserve LICENSE. |
| OpenMontage | Agentic end-to-end video production pipelines, tools and skills; README describes 12 pipelines, 100+ tools and 700+ skills/knowledge files | https://github.com/OpenMontageInc/OpenMontage | Upstream GitHub page identifies AGPL-3.0. License verified; review copyleft obligations and all third-party provider/assets before redistribution or deployment. Candidate for source snapshot after compliance review. |
| Concat | Local-first multitrack editor; subtitles, TTS, effects and export | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Candidate only. Resolve canonical upstream repository and independently verify license. |
| EffectCraft | Rust motion-design/compositing editor with effects, keyframes and render queue | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports MIT OR Apache-2.0; upstream license and repository identity still require verification. |
| Jellyfish | AI short-drama production workbench; script, storyboard, assets and shots | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Candidate only; resolve upstream and verify code, model and asset terms separately. |
| OpenDirector | Conversation/canvas-driven agent video workflow and timeline export | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports Apache-2.0; upstream verification required. |
| AID Studio | Self-hostable AI film/TV production workbench, model and agent administration | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports MIT; upstream verification required. |
| OpenReel Video | Browser/desktop timeline editing | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports MIT; upstream verification required. |
| CutVoke | Local-first editor with MCP interface for agent-driven timeline editing | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports MIT; upstream verification required. |
| MakeMyClip Editor | FFmpeg-based local timeline, CLI, MCP and skill | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports MIT; upstream verification required. |
| ComfyReel | ComfyUI-native film workbench with script, shot, voice, music and timeline nodes | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports MIT; upstream verification required. |
| OpenKatana | Agent-driven video editing engine, CLI, MCP and ComfyUI integration | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports Apache-2.0; upstream verification required. |
| Agent Video Toolkit | Agent skills, templates and commands for video production and QA | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports MIT; canonical upstream and skill-specific third-party assets need review. |
| Video Shotcraft | Shot recipes, storyboards, motion and frame-by-frame QA | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports Apache-2.0; upstream verification required. |
| Remocn | Agent skill/plugin and MCP for storyboard-first Remotion production | Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation | Index reports MIT; verify bundled components and their separate licenses. |
| rea-video | Reverse-engineer video shot-by-shot: visuals, captions, edit rhythm and sound | Discovery index: https://github.com/romanticamaj/awesome-video-toolkit | Candidate skill/tool; resolve upstream and verify license and any reference-media terms. |
| AutoCut | Transcript-based editing CLI | Discovery index: https://github.com/romanticamaj/awesome-video-toolkit | Candidate; verify canonical upstream and license. |
| auto-editor | Automatic silence/dead-section removal | Discovery index: https://github.com/romanticamaj/awesome-video-toolkit | Candidate; verify canonical upstream and license. |
| OpenChatCut | Local-first conversational multi-track editor with Skills/MCP | Discovery index: https://github.com/romanticamaj/awesome-video-toolkit | Candidate; verify canonical upstream and license. |

## Discovery indexes to preserve as references

- https://github.com/ZanePoe/awesome_ai_video_creation — broad taxonomy spanning editors, agentic production, skills/MCP, code-to-video, ComfyUI, digital humans, media CLIs and benchmarks.
- https://github.com/romanticamaj/awesome-video-toolkit — task-indexed tools for editing, captions, motion graphics, generation, upscaling and rendering.
- https://github.com/AaronAust1n/awesome-video-skills — code-rendered video engines, editing agents, production pipelines, MCP/control layers and reusable video skills.
- https://github.com/danielrosehill/AI-Video-Tools — agent-oriented video frameworks, ComfyUI integrations, MCPs and skills.
- https://github.com/sasateguh/awesome-ai-video-for-creators — creator-focused editing and production tools.

Indexes are discovery aids, not authoritative license records. Their star counts, maintenance scores and license labels can become stale and should not be copied into a permanent ranking without dated evidence.

## Suggested library placement

- `12-Video-Editing-and-Post-Production-Software/`: Concat, OpenReel Video, OpenChatCut, CutVoke, EffectCraft.
- `13-Compositing-VFX-and-Motion-Graphics/`: EffectCraft, HyperFrames motion templates, motion-design libraries.
- `16-Workflows-Pipelines-and-Automation/`: OpenMontage, Jellyfish, AID Studio, OpenDirector, ComfyReel.
- `17-Agent-Skills-MCP-Plugins-and-Extensions/`: Agent Video Toolkit, Video Shotcraft, Remocn, rea-video, FFmpeg Skill, MCP adapters.
- `18-APIs-SDKs-and-Deployment/`: HyperFrames CLI/engine integrations and verified MCP/SDK interfaces.
- `22-Production-Examples-and-Reference-Pipelines/`: reproducible end-to-end pipelines, test media provenance and rendered examples.
- `23-License-Security-and-Provenance-Records/`: license reviews, dependency notices, provenance manifests and import reports.

## Import gates

1. Resolve the canonical upstream repository from the project's own official page.
2. Read the repository LICENSE and any separate licenses for bundled models, templates, fonts, stock media, voice assets and sample projects.
3. Distinguish OSI-approved open-source code from source-available, noncommercial, dual-licensed and hosted-only products.
4. Record upstream URL, exact commit SHA, retrieval date, SPDX identifier, license file path, submodule/LFS status and import method.
5. Exclude secrets, credentials, private user data, build caches and dependency directories. Do not run setup scripts or install dependencies as part of ingestion.
6. Do not mirror model weights or datasets unless their redistribution terms explicitly permit it. Prefer official download links and checksums for large artifacts.
7. Store each repository as an isolated project folder; preserve its original structure and notices. Add a separate provenance manifest without rewriting upstream files.
8. Run automated static checks only in a sandboxed CI job; report tests as unrun unless actually executed.

## Current import status

This document adds research candidates only. HyperFrames is independently identified by its upstream repository as Apache-2.0. The remaining project licenses above are either discovery-index claims or unverified and are not authorization to redistribute. No source code, model weights, datasets or media assets are asserted to have been imported by this research batch.

## Source references

- HyperFrames upstream: https://github.com/heygen-com/hyperframes
- OpenMontage upstream: https://github.com/OpenMontageInc/OpenMontage (AGPL-3.0; includes multiple agent instructions, skills, pipeline definitions, tools, schemas and tests)
- Video ecosystem index: https://github.com/ZanePoe/awesome_ai_video_creation
- Task-indexed toolkit: https://github.com/romanticamaj/awesome-video-toolkit
- Video skills index: https://github.com/AaronAust1n/awesome-video-skills
- Agent video tools index: https://github.com/danielrosehill/AI-Video-Tools
- Creator tools index: https://github.com/sasateguh/awesome-ai-video-for-creators
