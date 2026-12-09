# Agent Pipeline Coding & R&D Template

## Repository scaffold
```text
agent-pipeline/
  README.md
  pyproject.toml
  src/agent_pipeline/
    contracts.py
    planner.py
    tools.py
    executor.py
    verifier.py
    policy.py
    telemetry.py
  tests/
    test_contracts.py
    test_policy.py
    test_pipeline.py
  examples/
  configs/
  docs/
```

## Core interfaces (illustrative Python)
```python
from dataclasses import dataclass
from typing import Any, Protocol

@dataclass
class Task:
    task_id: str
    goal: str
    payload: dict[str, Any]

@dataclass
class Result:
    task_id: str
    status: str
    data: dict[str, Any]
    evidence: list[str]

class Tool(Protocol):
    name: str
    def run(self, arguments: dict[str, Any]) -> dict[str, Any]: ...

def validate_task(task: Task) -> None:
    if not task.task_id or not task.goal:
        raise ValueError("task_id and goal are required")
    if len(task.goal) > 4000:
        raise ValueError("goal exceeds configured limit")

def run_pipeline(task: Task, allowed_tools: dict[str, Tool]) -> Result:
    validate_task(task)
    # Add a bounded planner, policy checks, tool-call budget,
    # timeouts, structured output validation and audit logging.
    # Never execute arbitrary model-generated code or shell commands.
    return Result(
        task_id=task.task_id,
        status="needs_implementation",
        data={},
        evidence=[],
    )
```

## Required engineering gates
- Typed input/output contracts and schema validation.
- Tool allowlist and argument validation.
- Per-task call, time, token and spend budgets.
- Sandboxed execution for untrusted code.
- Human approval for consequential external actions.
- Unit tests, integration tests, regression evaluation and failure injection.
- Trace IDs, audit trail, metrics and safe error handling.
- Reproducible configuration and versioned prompts/models.
