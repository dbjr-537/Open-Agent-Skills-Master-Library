# Research Expansion 09 — Guardrailed MCP Video Editing, QA, and Local Automation

**Date researched:** 2026-12-10  
**Status:** research catalog only; no source snapshots claimed imported.

## Priority discoveries

| Project | Upstream | License / access | Capabilities and fit | Import status |
|---|---|---|---|---|
| KinoCut | https://github.com/KyaniteLabs/kinocut | Apache-2.0 (as stated by upstream README) | Local MCP editing server, Python client, CLI, FFmpeg/HyperFrames integration; typed operations, non-destructive output defaults, approval before executing edits, black-frame/silence/loudness QA, and a Video Receipt recording requested and executed changes. | Candidate; inspect current LICENSE, dependency licenses, release maturity, and security before import. |
| MCP Video Gen | https://github.com/the-code-learner/MCP-video-gen | Verify repository LICENSE before import | Self-hosted MCP server exposing ComfyUI and Blender workflows plus media analysis, editing, FFmpeg, timeline, subtitles, speech, and audio utilities. Includes discovery of registered ComfyUI nodes and read-only scanning of mounted models/custom nodes. | Candidate; license and deployment/security review required. |
| MakeMyClip Editor | https://github.com/MakeMyClip/editor | MIT (upstream README) | Local FFmpeg editor driven through CLI/MCP/browser timeline; silence and repeated-take removal, transcript-based cuts using local whisper.cpp, captions, reframing, loudness, and exports for common NLEs. | Previously cataloged in Expansion 08; not imported. |
| Velorn | https://github.com/VelornLabs/velorn | GPL-3.0 (previously reviewed) | Desktop video workstation with MCP editing tools, project/timeline management, captions, effects, and export. Editing works locally; some generation workflows use Comfy Router credits, while local ComfyUI can be used. | Previously cataloged in Expansion 08; copyleft and cloud-credit boundaries require review. |
| Synkinema | https://github.com/dziksu/synkinema | MIT (previously reviewed) | Local-first desktop timeline editor with REST API, MCP server, CLI, FFmpeg, local projects, revision history, and undo. | Previously cataloged in Expansion 08; inspect installer and permissions before import. |

## Production architecture additions

1. **Ingest and provenance:** hash each source asset; record source path, codec, duration, frame rate, audio streams, and project ownership.
2. **Analysis:** scene boundaries, transcript, speaker turns, silence intervals, black-frame detection, audio peaks, and candidate highlight ranges.
3. **Plan:** create an explicit edit decision list (EDL) with source timecodes, target aspect ratio, caption style, music/voiceover references, and output profile.
4. **Human approval:** show a preview and a diff of planned edits; require approval before destructive operations or overwriting source assets.
5. **Execution:** invoke typed, bounded MCP/CLI operations; write to a new output path by default; never allow arbitrary shell strings from untrusted prompts.
6. **Quality gates:** verify file opens, expected duration, resolution, frame rate, audio presence, loudness target, black frames, silence, caption timing, and output checksum.
7. **Receipt and audit:** store the prompt/brief, approved EDL, tool versions, operation parameters, output hashes, QA results, and manual overrides.
8. **Export and archive:** create platform variants only from approved masters; retain project files and asset-license records.

## Safety and licensing gates

- Review MCP tool schemas, filesystem scope, subprocess calls, network behavior, and overwrite behavior before enabling a local automation server.
- Prefer typed arguments and allowlisted operations over arbitrary command execution.
- Review FFmpeg builds, codecs, fonts, music, voice models, and datasets separately; the editor's top-level license does not automatically cover dependencies/assets.
- Local transcription/editing can avoid uploading private footage, but connected agents may still send prompts or metadata to model providers.
- For synthetic voices, voice conversion, and lip-sync, require documented permission from the person whose identity/voice is used.
- Never import credentials, private keys, environment files, caches, or real service-account material. Quarantine repositories that trigger secret scanning; do not bypass push protection.

## Sources reviewed

- KinoCut: https://github.com/KyaniteLabs/kinocut
- MCP Video Gen: https://github.com/the-code-learner/MCP-video-gen
- MakeMyClip Editor: https://github.com/MakeMyClip/editor
- Velorn: https://github.com/VelornLabs/velorn
- Synkinema: https://github.com/dziksu/synkinema
- GitHub push-protection guidance: https://docs.github.com/en/code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-on-the-command-line

## Next import queue

1. KinoCut — inspect LICENSE and source tree, then run a secret/dependency scan before snapshot import.
2. MCP Video Gen — confirm license and inspect deployment bootstrap, mounted-volume scope, and authentication.
3. Add a reusable media QA test suite that validates exports independently of any one editor.
4. Add a standard EDL schema and Video Receipt JSON schema so different MCP editors can interoperate.
