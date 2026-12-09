# Fourth Research Pass — Agent Skills, Harnesses, and Python Frameworks

Research date: 2026-12-08

Status: discovery only. These are candidates for later source/license verification and import. Popularity is a discovery signal, not a security, quality, compatibility, or license approval.

## Priority skill collections and agent harnesses

| Repository | Focus | Candidate library folder |
|---|---|---|
| https://github.com/obra/superpowers | Engineering workflow skills: planning, TDD, debugging, review | GitHub/obra--superpowers |
| https://github.com/mattpocock/skills | Reusable coding-agent skills | GitHub/mattpocock--skills |
| https://github.com/affaan-m/ECC | Agent harness optimization, skills, memory, research and security | GitHub/affaan-m--ECC |
| https://github.com/addyosmani/agent-skills | Coding workflow skills | GitHub/addyosmani--agent-skills |
| https://github.com/thedotmack/claude-mem | Persistent agent memory | GitHub/thedotmack--claude-mem |
| https://github.com/paperclipai/paperclip | Multi-agent orchestration and work management | GitHub/paperclipai--paperclip |
| https://github.com/HKUDS/CLI-Anything | Agent-accessible CLI tooling | GitHub/HKUDS--CLI-Anything |
| https://github.com/vercel-labs/skills | Open Agent Skills installer and ecosystem tooling | GitHub/vercel-labs--skills |
| https://github.com/VoltAgent/awesome-agent-skills | Large cross-agent skill directory | GitHub/VoltAgent--awesome-agent-skills |
| https://github.com/trailofbits/skills | Security research and audit skills | GitHub/trailofbits--skills |
| https://github.com/wshobson/agents | Specialized agents, orchestrators, skills and commands | GitHub/wshobson--agents |
| https://github.com/agentskills/agentskills | Agent Skills specification and documentation | GitHub/agentskills--agentskills |
| https://github.com/openai/skills | Codex skills catalog | GitHub/openai--skills |
| https://github.com/github/awesome-copilot | Copilot instructions, agents and skills | GitHub/github--awesome-copilot |

## Python and agent framework candidates

| Repository | Focus |
|---|---|
| https://github.com/google/adk-python | Python Agent Development Kit |
| https://github.com/langchain-ai/langgraph | Stateful agent orchestration |
| https://github.com/pydantic/pydantic-ai | Typed Python agent framework |
| https://github.com/agno-agi/agno | Python agent platform |
| https://github.com/crewAIInc/crewAI | Multi-agent collaboration |
| https://github.com/microsoft/autogen | Multi-agent framework |
| https://github.com/deepagents/deepagents | Agent harness and planning patterns |
| https://github.com/PrefectHQ/fastmcp | Python MCP server/client framework |
| https://github.com/unclecode/crawl4ai | Python web crawling for AI workflows |
| https://github.com/unclecode/llama-index | Data framework for LLM applications |

## Additional catalogues for further expansion

- https://github.com/thinkjones/agentic-tools — structured catalog of agent-development repositories.
- https://agenttoolradar.com/ — skills, MCP servers, tooling and IDE integrations.
- https://github.com/open-agent-craft/awesome-agent-skills — cross-agent skills and MCP reference index.
- https://github.com/verkavo/awesome-ai-devtools-1 — AI developer tooling map.

## Current research notes

- A December 2026 roundup reports that reusable skills, agent memory and codebase-context tools are among the fastest-growing categories. Treat its rankings as a lead list, not a verified import queue.
- A separate live directory indexes more than 1,700 resources across agent skills, MCP servers and developer tooling. Deduplicate by canonical repository URL before adding candidates.
- GitLab's unauthenticated Projects API can return public projects with limited attributes. Its Search API requires authentication; therefore, do not describe anonymous global GitLab search as available. Public project discovery can use the Projects API with search parameters, topic pages and known group namespaces.
- Bitbucket Cloud repository listing is workspace-oriented; broad public discovery requires collecting candidate workspaces and links rather than assuming a global search API.

## Import gate

Before importing any candidate:
1. Resolve canonical repository URL and default branch.
2. Inspect repository license and every applicable LICENSE/NOTICE file.
3. Check submodules, Git LFS pointers, generated artifacts, datasets, and embedded third-party content.
4. Preserve source history metadata, attribution, notices and upstream commit SHA.
5. Record status as discovered, reviewed, queued, imported, skipped, or failed.
6. Do not commit large model weights or datasets by default; catalog exact revision, license, checksums and download instructions.
