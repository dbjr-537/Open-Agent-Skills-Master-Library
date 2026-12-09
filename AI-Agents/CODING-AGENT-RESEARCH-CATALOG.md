# Coding Agent Research Catalog

This is a curated starting register for autonomous software-engineering agents. It is not a ranking and does not imply that a project is safe for unrestricted execution. Recheck the upstream default branch, release activity, license file, dependencies, and security model before use.

## Primary candidates

| Project | Repository | What it is | License evidence / status | Research note |
|---|---|---|---|---|
| OpenCode | https://github.com/anomalyco/opencode | Provider-flexible terminal coding agent | GitHub repository page displays MIT; verify current root LICENSE and component exceptions | Inspect tool permissions, provider adapters, client/server design, plugin model |
| mini-SWE-agent | https://github.com/SWE-agent/mini-swe-agent | Minimal agent for software issue resolution | Verify current LICENSE before import | SWE-agent maintainers say this is now their primary development focus |
| SWE-agent | https://github.com/SWE-agent/SWE-agent | Research agent that takes repository issues and attempts fixes | MIT stated by upstream | Useful research baseline; upstream recommends mini-SWE-agent for new use |
| Aider | https://github.com/Aider-AI/aider | Terminal pair-programming agent | Verify current LICENSE and third-party notices | Study repository mapping, edit formats, lint/test loops |
| Goose | https://github.com/block/goose | Extensible local developer agent with MCP integrations | Verify current LICENSE and packaged components | Study extension architecture, provider setup, local tool execution |
| OpenHands | https://github.com/All-Hands-AI/OpenHands | Software development agent and SDK | Previously catalogued; verify exact component licenses | Study workspace isolation and agent runtime boundaries |
| Qwen Code | https://github.com/QwenLM/qwen-code | Terminal coding agent associated with Qwen models | Verify current Apache-2.0 notice and dependencies | Compare model-specific and provider-neutral workflows |
| Cline | https://github.com/cline/cline | IDE-based coding agent | Verify current Apache-2.0 notice and extension dependencies | Study user approvals and IDE integration |
| Kilo Code | https://github.com/Kilo-Org/kilocode | IDE/CLI coding agent | Verify current MIT notice and components | Compare model/provider routing and task modes |
| Codex CLI | https://github.com/openai/codex | Terminal software engineering agent | Verify current Apache-2.0 notice and bundled components | Study sandbox and command approval policy |
| Gemini CLI | https://github.com/google-gemini/gemini-cli | Terminal agent for development tasks | Verify current Apache-2.0 notice and dependencies | Study extension and tool authorization model |

## Research workflow

1. Confirm the canonical upstream repository and default branch.
2. Read root LICENSE, NOTICE, and any nested license files.
3. Inspect README, security policy, threat model, and sandbox documentation.
4. Record language, runtime, model providers, local-model support, tools, and persistence.
5. Inspect install scripts and dependency lockfiles before running anything.
6. Evaluate permissions, filesystem scope, network access, shell execution, and secrets handling.
7. Test in an isolated disposable environment with a non-production repository.
8. Record exact commit SHA, release, test date, and observed results.

## Source status definitions

- **Discovered:** repository identified; no license or runtime audit completed.
- **License indicated:** upstream page or README displays a license; exact tree/component review still required.
- **License verified:** exact applicable license text reviewed for the intended files.
- **Tested:** installed and exercised in a recorded isolated environment.
- **Imported:** files actually copied with license/notice preservation and verified paths.
- **Rejected/hold:** archived, unclear rights, unsafe execution boundary, or unacceptable dependencies.

Do not label a project imported merely because a link appears in this catalog.
