# Agent Skill Development Template

## Skill identity
- Name/version:
- Purpose and intended user:
- Use when / do not use when:
- Maintainer and license/source:

## Contract
- Required inputs and schema:
- Optional inputs:
- Output schema:
- Error states and escalation:

## Procedure
1. Check prerequisites and permissions.
2. Validate inputs and classify trust level.
3. Execute deterministic steps and bounded tool calls.
4. Validate outputs against the contract.
5. Record provenance and relevant evidence.
6. Escalate uncertainty or consequential actions for human review.

## Tool contract
| Tool | Purpose | Permission | Input validation | Side effects |
|---|---|---|---|---|
| | | read/write | | |

## Quality and security
Include positive, negative and edge-case tests; least-privilege access; untrusted-input handling; secret handling; network/file boundaries; approval gates; tested environment; dependencies; examples; limitations; license and source metadata.
