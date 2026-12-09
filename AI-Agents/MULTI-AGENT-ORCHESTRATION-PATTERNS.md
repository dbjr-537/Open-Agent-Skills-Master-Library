# Multi-Agent Orchestration Patterns

Use multiple agents only when role separation, parallel work, or independent verification provides measurable value. A single bounded agent is often cheaper and easier to secure.

## Common patterns

| Pattern | Structure | Good fit | Main risk |
|---|---|---|---|
| Sequential pipeline | A → B → C | Research, draft, review | Errors propagate |
| Supervisor/specialists | Supervisor delegates bounded tasks | Distinct expertise | Supervisor bottleneck |
| Fan-out/fan-in | Parallel workers, one synthesizer | Independent research | Duplicate work |
| Planner/executor | Plan then approved execution | Multi-step workflows | Plan drift |
| Critic/verifier | Independent check | High-value claims or code | Correlated errors |
| Event-driven | Agents react to durable events | Long-running processes | Race/replay issues |
| Human-in-loop | Pause for approval | Consequential decisions | Review latency |

## Shared task envelope

Every delegated task should carry unique task/parent IDs, tenant and authorized principal, narrow objective and exclusions, allowed sources/tools, expected output schema, deadline and budgets, evidence requirements, and completion/escalation conditions.

Do not let agents silently expand scope or grant permissions to one another.

## Coordination rules

1. Define the workflow as a state machine or explicit graph.
2. Keep durable state outside model context.
3. Make task submission and completion idempotent.
4. Bound retries, deadlines, concurrency, and cost.
5. Pass structured artifacts rather than full histories by default.
6. Preserve provenance and citations across handoffs.
7. Independently verify consequential claims.
8. Require human approval for external writes, financial actions, legal filings, account changes, and destructive operations.
9. Stop on unresolved authorization, conflicting evidence, or exhausted budgets.

## Evaluation metrics

Task completion/correctness; evidence coverage; tool-call precision; handoff loss; duplicate work; latency and cost per successful task; policy violations; human intervention rate; and recovery after worker/provider failure.

## Frameworks to compare

- LangGraph: https://github.com/langchain-ai/langgraph
- Microsoft Agent Framework: https://github.com/microsoft/agent-framework
- OpenAI Agents SDK: https://github.com/openai/openai-agents-python
- CrewAI: https://github.com/crewAIInc/crewAI
- Agno: https://github.com/agno-agi/agno
- Pydantic AI: https://github.com/pydantic/pydantic-ai

Choose based on durability, tracing, human approval, provider support, deployment, license, and operational complexity.
