# Agentic Video Production — New Research Wave

**Research date:** 2026-12-10

## Newly identified tools

| Project | Function | License/handling | Upstream |
|---|---|---|---|
| HyperFrames | Agent-operated video editing and deterministic HTML/CSS/JS-to-MP4 rendering | Apache-2.0 confirmed by upstream README; source import eligible, check third-party assets separately | https://github.com/heygen-com/hyperframes |
| ComfyReel | ComfyUI-based film/video workbench with scripts, shots, timeline, 3D director and agent/MCP control | MIT reported by discovery index; verify current upstream LICENSE before copying | Search upstream from https://github.com/topics/comfyui |
| OpenScene | Local video editor designed for AI-agent timeline operation | MIT reported by discovery index; verify repository and license | Search upstream from https://github.com/topics/video-editor |
| OpenKatana | Agent-driven editing engine, CLI, MCP and ComfyUI integration | Apache-2.0 reported by discovery index; verify current source | Search upstream from https://github.com/topics/ai-video |
| Cutline | Browser timeline editor with MCP control | MIT reported by discovery index; verify repository and license | Search upstream from https://github.com/topics/video-editor |
| Manim Community | Programmatic mathematical and technical animation | MIT; source import candidate | https://github.com/ManimCommunity/manim |
| Motion Canvas | Programmatic motion graphics and animation | MIT; source import candidate | https://github.com/motion-canvas/motion-canvas |

Discovery index: https://github.com/ZanePoe/awesome_ai_video_creation

## Import decision

HyperFrames, Manim Community and Motion Canvas are selected for the first automated source-snapshot batch. The workflow is in `.github/workflows/import-video-projects.yml`.

ComfyReel, OpenScene, OpenKatana and Cutline remain discovery candidates until their canonical repository URLs, exact LICENSE files, third-party components and current maintenance state are independently checked. Do not copy based solely on a secondary index's license label.

## Import behavior and limits

- Each selected project is copied into its own directory under `Projects/`.
- A metadata file records upstream URL, exact source commit, import date and acquisition limitations.
- The workflow uses shallow clones; upstream Git history is not copied.
- Git LFS smudge is disabled to avoid silently downloading large binaries; LFS pointer files may remain.
- Environment files, credentials, keys, local caches, dependency directories and Git internals are excluded.
- Source is copied, not installed, executed, built or tested.
- Review the original project license and licenses for bundled assets, fonts, media, models and datasets before reuse.

## Further acquisition queue

1. ComfyUI-VideoHelperSuite and AnimateDiff-Evolved extensions.
2. ComfyUI-LTXVideo integration.
3. PySceneDetect and OpenTimelineIO.
4. FFmpeg-based automation and media quality checks.
5. Video generation model inference code; checkpoint weights separately.
6. Agent skills, MCP server definitions, reusable prompts and production templates.

## Status

The workflow and this research record are committed separately from the upstream source trees. The three selected source repositories are not considered imported until the GitHub Actions workflow completes successfully and the destination directories are verified.