# Third Research Pass — New AI Agent, Skills, and Python Sources

Research date: 2026-12-08 (web discovery pass)

This is a discovery queue, not an import record. None of the entries below should be treated as copied until the importer records a successful snapshot and its source commit. Check each repository's current license, subdirectory-level licensing, model/data terms, and redistribution obligations immediately before import.

## New high-priority candidates

| Repository | Focus | Why it belongs in this library |
|---|---|---|
| https://github.com/NousResearch/hermes-agent | Personal AI agent | Persistent memory, tools, agent workflows |
| https://github.com/bytedance/deer-flow | Long-horizon research/coding agent | Sandboxes, memory, tools, subagents and skill workflows |
| https://github.com/HKUDS/nanobot | Lightweight personal agent | Python agent framework, tools, memory, MCP and automation |
| https://github.com/anthropics/skills | Agent skills | Public collection of reusable Agent Skills |
| https://github.com/Shubhamsaboo/awesome-llm-apps | LLM apps and agent examples | Broad discovery index of agents, skills and RAG apps |
| https://github.com/langflow-ai/langflow | Visual agent/workflow builder | Visual construction and deployment of AI workflows |
| https://github.com/Graphify-Labs/graphify | Codebase knowledge graph | Indexes code, docs, schemas, configs and documents |
| https://github.com/shareAI-lab/learn-claude-code | Coding-agent learning project | Agent harness concepts and implementation examples |
| https://github.com/headroomlabs-ai/headroom | Context optimization | Compresses tool outputs, logs and RAG chunks |
| https://github.com/google-gemini/gemini-cli | Terminal coding agent | Open-source command-line AI agent |
| https://github.com/firecrawl/firecrawl | Web data extraction | Crawl/search infrastructure useful to research agents |
| https://github.com/microsoft/markitdown | Python document conversion | Converts office and other files to Markdown |
| https://github.com/agno-agi/agno | Agent platform | Agent teams, tools, memory and knowledge workflows |
| https://github.com/AG2AI/AG2 | Multi-agent framework | Community continuation in the AutoGen ecosystem |

## Important license-screening observations

- Repository-level license labels are only an initial filter. Verify the actual LICENSE and NOTICE files, third-party assets, model cards, datasets, and any separately licensed folders.
- Some widely used AI projects have changed licenses or use mixed licensing. A directory entry or popularity ranking is not evidence that the entire project can be redistributed.
- Model weights should normally be catalogued with model-card URL, exact revision, license, checksums, format and download instructions rather than committed wholesale to Git.
- Preserve each imported upstream project in its own folder and retain its original notices and attribution.

## Cross-platform discovery notes

### GitLab
GitLab's official Projects API documents unauthenticated access to public projects and supports project search and pagination. Its Search API documents project and code search scopes, but instance-wide search requires authentication. Use public project discovery and repository metadata first; do not assume global code search is available anonymously.

- Projects API: https://docs.gitlab.com/api/projects/
- Search API: https://docs.gitlab.com/api/search/

### Bitbucket
Bitbucket Cloud's official repository API documents listing repositories within a specified workspace and retrieving individual repositories. This is useful for workspace-by-workspace discovery, but it is not a universal anonymous global search endpoint. Build a crawler around known public workspaces, topic pages, and discovered project links; record the discovery method and avoid claiming a complete Bitbucket-wide search.

- Repositories API: https://developer.atlassian.com/cloud/bitbucket/rest/api-group-repositories/

## Research references
- AI-agent repository directory: https://www.infowebworld.com/developers/open-source/topics/ai-agents
- Open-source data and AI project directory, including license-change flags: https://repos.fru.dev/projects
- Python agent repository index: https://specstream.ai/data/repositories/agents/python
