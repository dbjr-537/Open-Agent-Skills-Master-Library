# Python API Automation Template

## Recommended layout
```text
api-automation/
  pyproject.toml
  .env.example
  src/app/
    client.py
    config.py
    schemas.py
    workflow.py
  tests/
  README.md
```

## Example client pattern
```python
import os
import requests

class ApiClient:
    def __init__(self, base_url: str, token_env: str = "API_TOKEN"):
        self.base_url = base_url.rstrip("/")
        token = os.environ.get(token_env)
        if not token:
            raise RuntimeError(f"Missing environment variable: {token_env}")
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get_json(self, path: str, timeout: int = 20):
        response = self.session.get(
            f"{self.base_url}/{path.lstrip('/')}",
            timeout=timeout,
        )
        response.raise_for_status()
        return response.json()
```

## Production hardening
Add typed schemas, retry only safe/idempotent operations, exponential backoff with jitter, rate-limit handling, request IDs, structured logs with redaction, bounded concurrency, tests with mocked HTTP responses, and explicit approval for write operations. Keep secrets in environment/secret management, never in source code.
