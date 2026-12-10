# Research Expansion 08 — Local Agent Editors, MCP Production, and Workflow Intake

**Research date:** 2026-12-10  
**Status:** verified repository research; candidates are not yet imported source snapshots.  
**Library:** GenAI-Media/Video/AI-VIDEO-CREATION-MASTER-LIBRARY

## Executive summary

This batch adds three concrete local editing/workstation projects and a refreshed official ComfyUI workflow source. These projects solve different parts of production and should not be conflated:

- **MakeMyClip Editor** focuses on deterministic editing of existing footage: transcript cuts, silence/retake removal, captions, reframing, loudness, and pro-editor interchange.
- **Synkinema** combines a desktop timeline editor with a headless FFmpeg engine, REST API, MCP server, CLI, project revisions, and local media storage.
- **Velorn** is a broader AI video workstation around generation and editing, including project organization, workflows, timeline tools, and 100+ MCP tools; some generation tabs use Comfy Router credits, while local models/workflows use a local ComfyUI instance.

These are useful complements to generative models such as Wan and LTX. A generative model creates or transforms footage; an editing engine assembles, trims, captions, mixes, and exports footage. A complete production system needs both.

## 1. Verified local agent-editing projects

### A. MakeMyClip Editor
- Repository: https://github.com/MakeMyClip/editor
- License verified from upstream LICENSE: **MIT**.
- README verified from upstream: https://github.com/MakeMyClip/editor/blob/main/README.md
- Primary role: local-first editor operated by an AI agent through CLI, MCP, or browser timeline.
- Documented functions: silence removal, local whisper.cpp transcription, transcript-based cutting, repeated-take removal, captions, aspect-ratio reframing, loudness normalization, short extraction, J/L cuts, and exports/interchange for Final Cut Pro, DaVinci Resolve, and Premiere Pro.
- Dependency note: FFmpeg is a separate executable with its own build/license; upstream README calls out that bundled FFmpeg builds can be GPLv3 and platform-specific. Do not assume the MIT application license makes every bundled dependency MIT.
- API maturity note: upstream README describes the project as pre-1.0 and advises pinning a version where schemas matter.
- Strong use case: editing recorded interviews, tutorials, podcasts, talking-head videos, and social clips without uploading source footage to a hosted editing service.
- Intake recommendation: **high priority**. Review package lockfiles, bundled binaries, whisper model download terms, and test fixtures; then import source with the exact upstream commit SHA and LICENSE.

### B. Synkinema
- Repository: https://github.com/dziksu/synkinema
- License verified from upstream LICENSE: **MIT**.
- README verified from upstream: https://github.com/dziksu/synkinema/blob/main/README.md
- Primary role: local-first video editor for people and agents, sharing one editable project/timeline.
- Documented interfaces: desktop Studio, headless FFmpeg engine, REST API, MCP server, and CLI.
- Documented project controls: local project/media/export storage, revision history, undo, and agent operations through MCP.
- Security/deployment note: README documents a Docker-backed setup and a host launcher that keeps local CLI credentials outside the Docker backend; preserve this separation when evaluating deployment.
- Operational caution: inspect container images, installer scripts, network exposure, volume permissions, and CLI credential handling before running. Do not run the README's shell installer during catalog intake.
- Strong use case: a human editor and an AI agent collaborating on the same project with local media.
- Intake recommendation: **high priority**. Pin a release/commit, import source and license, and separately record Docker image digests and installer checksums if used.

### C. Velorn
- Repository: https://github.com/VelornLabs/velorn
- License verified from upstream LICENSE: **GPL-3.0**.
- README verified from upstream: https://github.com/VelornLabs/velorn/blob/main/README.md
- Primary role: desktop AI video workstation for planning, generation, asset management, timeline editing, captions, effects, and export.
- Documented agent support: 100+ MCP tools and an integrated assistant; agent workflows can generate media, build timelines, and mix audio.
- Generation architecture: README distinguishes editing/project/MCP functions that work without ComfyUI from Visuals/Sound generation tabs that use Comfy Router credits; local models and custom workflows run through a local ComfyUI instance.
- Strong use case: an integrated creator workstation that coordinates generated shots and conventional timeline editing.
- License note: GPL-3.0 is a copyleft license. Review distribution, modification, and combined-work obligations before embedding or redistributing it in a proprietary product. Treat Comfy Router, ComfyUI, model checkpoints, and provider services as separate dependencies with separate terms.
- Intake recommendation: **high technical priority; legal review required** before any commercial product integration.

## 2. Official ComfyUI workflow discovery

### ComfyUI Workflow Hub
- Official workflow catalog: https://comfy.org/hub/workflows/
- Video category: https://comfy.org/hub/workflows/?capability=Video
- Video-to-video category: https://comfy.org/hub/workflows/?capability=Video+to+Video
- The official hub currently exposes workflows for image-to-video, text-to-video, first/last-frame interpolation, multi-shot/storyboard creation, video editing, restoration, character/motion control, and audio/video tasks.
- Examples surfaced in the current official catalog include Wan 2.1/2.2 and newer Wan workflow families, LTX-2.3, audio-driven generation, lip-sync, object removal, frame interpolation, and video restoration.
- Classification: workflow discovery portal, not a blanket open-source license for every workflow or hosted model. Each workflow may invoke partner APIs, paid credits, or model files with separate terms.
- Intake: store the individual workflow page, author, workflow JSON, custom-node list, model identifiers, provider dependencies, and the terms applicable to each dependency. Do not bulk-download model weights.

### LTX ComfyUI integration documentation
- Official documentation: https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/
- Current docs describe built-in ComfyUI templates for text-to-video, image-to-video, and first-frame/last-frame video generation.
- The docs advise beginning at lower resolution and fewer frames, then increasing quality after a successful test. They also describe lower-VRAM quantized options; actual support depends on GPU architecture and workflow.
- Advanced workflow examples are maintained in the LTX ComfyUI integration repository: https://github.com/Lightricks/ComfyUI-LTXVideo
- Intake: capture docs and workflow references, but record exact model revision, quantization, VRAM, resolution, and frame count for each tested configuration.

## 3. Production pipeline architecture to implement in this library

1. **Ingest:** media inventory, hashes, source/rights metadata, frame rate, dimensions, duration, audio streams.
2. **Understand:** local transcription, diarization where appropriate, scene detection, shot/subject descriptions, and searchable timecodes.
3. **Plan:** script, storyboard, shot list, continuity references, aspect ratio, delivery specs, and approval gates.
4. **Generate:** model-specific image/video/audio workflows; record prompts, seeds, model versions, LoRAs, samplers, and provider costs.
5. **Edit:** deterministic FFmpeg or timeline operations; agent requests should be schema-validated, reversible, and logged.
6. **Finish:** captions, audio mix, loudness, color, transitions, upscaling, frame interpolation, and format conversion.
7. **Quality assurance:** decode test, black-frame/silence checks, caption timing, audio peak/loudness, resolution/fps, duration, and visual review.
8. **Publish/archive:** export manifest, license/consent records, source hashes, project file, and a reproducible dependency lock.

## 4. Standard intake record required for every project

Every imported repository or workflow should include:

- Canonical upstream URL and project name.
- Upstream commit SHA or immutable release tag.
- Retrieval timestamp and source archive checksum.
- Exact LICENSE file and SPDX identifier where valid.
- Separate license/terms for model weights, datasets, fonts, stock media, and third-party binaries.
- Dependencies and required runtime versions.
- Whether the project is local-only, API-backed, hybrid, or cloud-hosted.
- Whether it sends user media off-device and what provider/account is required.
- GPU/VRAM/storage prerequisites and tested hardware.
- Security review: installer scripts, shell commands, MCP permissions, file access, network access, and secret handling.
- Import decision: approved, approved with restrictions, research-only, blocked, or needs legal review.

## 5. Prioritized source-import queue

| Priority | Project | License/status | Reason |
|---|---|---|---|
| 1 | MakeMyClip Editor | MIT; verify bundled FFmpeg separately | Clear local editing role and explicit MCP/CLI workflow |
| 2 | Synkinema | MIT | Local timeline + MCP + REST + CLI integration |
| 3 | Velorn | GPL-3.0; legal review | Broad integrated workstation and agent tool surface |
| 4 | ComfyUI workflow JSON examples | Per-workflow/dependency terms | Reusable model-specific pipelines; dependencies vary |
| 5 | LTX ComfyUI examples | Per model/workflow terms | Practical T2V/I2V/first-last-frame starting points |

## 6. Import and security boundaries

- Do not execute repository install scripts as part of importing source.
- Do not copy tokens, environment files, private keys, service-account JSON, or real credentials.
- Reject or quarantine any source snapshot that triggers secret scanning; do not bypass GitHub push protection.
- Keep third-party code under its own project directory with upstream LICENSE and notices intact.
- Do not place model weights, datasets, generated media, or large binaries in Git unless their redistribution rights and repository-size suitability are established.
- Keep an import report with accepted, skipped, rejected, and quarantined paths and reasons.
- Use an allowlist of source directories from the import report; never stage the entire shared import root indiscriminately.

## 7. References

- MakeMyClip Editor: https://github.com/MakeMyClip/editor
- Synkinema: https://github.com/dziksu/synkinema
- Velorn: https://github.com/VelornLabs/velorn
- ComfyUI Workflow Hub: https://comfy.org/hub/workflows/
- ComfyUI video workflows: https://comfy.org/hub/workflows/?capability=Video
- LTX ComfyUI integration: https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/

**Import status:** this research file catalogs verified upstream repositories and documentation. It does not claim that these projects have been copied into the library.
