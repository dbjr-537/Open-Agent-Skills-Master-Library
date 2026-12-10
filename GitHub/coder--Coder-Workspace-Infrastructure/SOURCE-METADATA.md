# Coder Workspace Infrastructure

- **Upstream project:** Coder
- **Upstream repository:** https://github.com/coder/coder
- **Official workspace page:** https://coder.com/solutions/workspaces
- **Upstream default branch:** main
- **Upstream snapshot tree:** `5805dc0d61e031c1093bb1e6d3225d8cf487067a`
- **Upstream license:** AGPL-3.0 for the main project; preserve `LICENSE.enterprise` and verify its separate terms before use.
- **Local folder:** `GitHub/coder--Coder-Workspace-Infrastructure/`

## Import status: partial

Eight upstream root files have been copied into this folder, preserving their original names and contents. Two additional local skill reference files summarize selected upstream agent-review skills (they are not full verbatim copies):

- `README.md`
- `LICENSE`
- `LICENSE.enterprise`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `CODE_OF_CONDUCT.md`
- `AGENTS.md`
- `CLAUDE.md`
- `.agents/skills/coder-agents-review/SKILL-REFERENCE.md`
- `.agents/skills/deep-review/SKILL-REFERENCE.md`

The upstream tree was enumerated during intake, but a full path-by-path inventory file could not be committed through the current connector workflow.

The upstream snapshot contains 14,915 tree entries: 13,652 files and 1,263 directories, with approximately 188,660,874 bytes of file content. The inventory is complete for the captured tree and is not a substitute for the file contents.

## Not yet copied

The remaining source tree has not been transferred. This includes Go/TypeScript source, documentation subtrees, templates, tests, scripts, assets, generated files, binaries, Git LFS content and any submodule content. The connected GitHub transfer tools support text blobs and Git tree commits, but do not provide a repository archive/clone transfer or binary download/upload path in this workflow. Therefore, no claim is made that the full project has been mirrored.

## Rights and preservation

The main repository advertises AGPL-3.0. Keep its full license and attribution with the copied source. The repository also contains a separate `LICENSE.enterprise`; do not assume enterprise files or separately licensed dependencies share the root AGPL terms. Check all subdirectories, bundled assets, dependencies, model files, submodules and generated artifacts individually. Do not copy assets whose redistribution rights are unclear.

## Integration relevance

Coder provides self-hosted cloud development workspaces and infrastructure for AI coding agents. It supports Terraform-defined workspaces, IDE/SSH access, agent isolation, centralized governance and self-hosted model configurations. It can be evaluated as a workspace execution layer for AgentForge, not as a replacement for AgentForge's model gateway or agent orchestration.

## References

- https://github.com/coder/coder
- https://github.com/coder/coder/blob/main/LICENSE
- https://github.com/coder/coder/blob/main/LICENSE.enterprise
- https://coder.com/docs
- https://coder.com/solutions/workspaces
