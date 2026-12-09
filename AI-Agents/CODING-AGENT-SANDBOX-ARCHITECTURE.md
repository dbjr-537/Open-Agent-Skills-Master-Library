# Coding Agent Sandbox Architecture

A coding agent can read, modify, and execute code. Treat it as an untrusted workload, even when the model and agent framework are trusted.

## Reference architecture

```text
User / IDE / GitHub issue
        |
Authentication + tenant authorization
        |
Task API + policy engine
        |
Queue / run coordinator ---- audit log
        |
Disposable isolated workspace
  |         |          |
model API  tool proxy  test runner
  |         |          |
provider   allowlist   bounded commands
        |
Patch + test results + evidence
        |
Independent review + human approval
        |
Pull request / export
```

## Isolation requirements

- Run each task in a disposable container, microVM, or similarly isolated workspace.
- Use an unprivileged user; drop unnecessary Linux capabilities.
- Do not mount host home directories, Docker sockets, cloud credentials, or production secrets.
- Make the source checkout writable only inside the task workspace.
- Restrict outbound network access to required registries and model endpoints.
- Apply CPU, memory, process, disk, execution-time, and output-size quotas.
- Use a read-only base image and ephemeral writable layer.
- Destroy the workspace after collecting approved artifacts.
- Keep the model API credential in a broker/proxy where possible; scope and rotate it.

## Tool policy

Classify tools as read-only, workspace-write, network, or external-write. Each tool needs a schema, authorization rule, timeout, resource limit, and audit event. Require explicit approval for creating pull requests, publishing packages, modifying remote branches, deploying, or changing external systems.

## Data and prompt-injection controls

Repository files, issue text, build logs, package metadata, and webpages are untrusted input. They may contain malicious instructions. Treat them as data, not policy. Keep system policy and tool authorization outside retrieved content. Never let an agent disclose secrets because a README or test fixture asks it to.

## Output review

Before accepting a patch:
1. Inspect the diff and changed-file list.
2. Run formatters, static analysis, unit and integration tests.
3. Check for secrets, dependency changes, license changes, and generated binaries.
4. Confirm no unrelated files or workflow permissions were modified.
5. Compare behavior against explicit acceptance criteria.
6. Require a human reviewer for high-impact repositories or external actions.

## Minimum threat-model questions

- Can the agent read files outside its assigned checkout?
- Can it access cloud metadata or host credentials?
- Can it exfiltrate source or secrets over the network?
- Can it install or execute arbitrary dependencies?
- Can it modify CI workflows or repository permissions?
- Can one tenant inspect another tenant's workspace or artifacts?
- Are logs and artifacts scrubbed of credentials and personal data?
