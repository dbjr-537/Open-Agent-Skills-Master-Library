# TypeScript Agent Service Template

A provider-neutral outline for a bounded, observable agent service.

## Suggested layout

```text
src/
  config/env.ts
  domain/types.ts
  providers/model-provider.ts
  agents/task-agent.ts
  tools/registry.ts
  tools/example-tool.ts
  services/task-service.ts
  http/routes.ts
  observability/logger.ts
tests/{unit,integration,evals}/
```

## Core contracts

```ts
export type AgentRequest = {
  requestId: string;
  tenantId: string;
  userId: string;
  task: string;
  maxSteps: number;
  deadlineMs: number;
};

export type ToolResult<T = unknown> =
  | { ok: true; data: T }
  | { ok: false; code: string; message: string };

export interface AgentTool<TInput, TOutput> {
  name: string;
  description: string;
  execute(input: TInput, context: {
    requestId: string; tenantId: string; userId: string; signal: AbortSignal;
  }): Promise<ToolResult<TOutput>>;
}
```

## Execution policy

1. Authenticate before starting a run.
2. Resolve tenant and permissions server-side; never trust model-supplied identity.
3. Select tools from a server-side allowlist.
4. Validate arguments with runtime schemas (for example, Zod).
5. Enforce step, time, concurrency, token, and spend budgets.
6. Require approval for consequential external writes.
7. Audit tool name, actor, redacted arguments, outcome, and duration.
8. Return a stable run ID and safe status; never expose stack traces or secrets.

## Control-loop pseudocode

```ts
while (!state.finished && state.steps < request.maxSteps) {
  if (Date.now() >= deadline) throw new Error("deadline_exceeded");
  const proposal = await model.nextAction(state, { signal });
  const tool = registry.getAllowed(proposal.toolName, principal);
  const input = tool.schema.parse(proposal.arguments);
  const decision = await policy.authorize(principal, tool, input);
  if (!decision.allowed) { state.addPolicyDenial(tool.name); continue; }
  const result = await tool.execute(input, context);
  state.addToolResult(tool.name, redact(result));
}
```

Never run model-generated code in the application process.

## Acceptance tests

- Unknown tools and invalid arguments are rejected.
- Cross-tenant access is denied.
- Deadlines cancel outstanding work.
- Step and spend budgets stop runaway loops.
- Approval-gated writes cannot proceed without approval.
- Logs redact secrets and sensitive payloads.
