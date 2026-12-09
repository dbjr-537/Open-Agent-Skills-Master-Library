# Local Coding Model Deployment Template

Use this template to evaluate and deploy a local coding model behind a controlled API. Complete all fields before exposing the service to other users.

## 1. Goal and constraints

- Primary task: autocomplete / code generation / repo Q&A / code review / issue repair / agent tool use
- Users and workspaces:
- Data sensitivity:
- Offline requirement:
- Commercial deployment:
- Target latency and throughput:
- Budget:
- Host hardware:

## 2. Model and rights

- Model name and publisher:
- Canonical model-card URL:
- Exact revision:
- Weight format and quantization:
- License URL and identifier:
- Commercial-use conditions:
- Acceptable-use restrictions:
- Training-data disclosure:
- Model tokenizer and chat template:
- Tool-call format:
- Approved by / date:

## 3. Runtime

- Runtime: llama.cpp / Ollama / vLLM / SGLang / MLX / other
- Runtime version:
- OS and kernel:
- Driver / CUDA / ROCm / Metal:
- Model architecture supported by this version:
- Serving API:
- Context limit configured:
- Max concurrent requests:
- Cache and storage paths:

## 4. Memory and performance test

Record measured values; do not substitute parameter-count arithmetic for a real test.

| Metric | Target | Measured |
|---|---:|---:|
| Model artifact size | | |
| Peak GPU memory | | |
| Peak system RAM | | |
| KV cache at target context | | |
| Time to first token | | |
| Prefill throughput | | |
| Decode throughput | | |
| Concurrent requests | | |
| Tool-call success rate | | |

Test at short, median and maximum expected context lengths. Include at least one multi-turn repository task and one malformed/tool-error recovery test.

## 5. Network and security

- Bind address and port:
- Authentication method:
- TLS termination:
- Allowed client identities:
- Rate and token limits:
- Request size limits:
- Audit events:
- Data retention:
- Log redaction:
- Model download integrity check:
- Container / process isolation:
- Untrusted code execution sandbox:
- Egress policy:
- Patch and rollback plan:

Do not run model-generated shell commands on the inference host with ambient credentials. Use a separate disposable execution environment with scoped credentials and human approval for destructive or external actions.

## 6. Evaluation and acceptance

- Task set and version:
- Baseline model:
- Benchmark harness and commit:
- Temperature / sampling:
- Token and time budget:
- Pass criteria:
- Regression thresholds:
- Human review procedure:
- Known failure modes:
- Approval / rollback owner:

## 7. Operations

- Health endpoint:
- Metrics:
- Trace correlation:
- Queue and backpressure:
- Model update process:
- Cache invalidation:
- Backup / recovery:
- Incident contact:
- Cost allocation:
- Monthly license and security review:
