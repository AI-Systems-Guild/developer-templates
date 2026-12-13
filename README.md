# AI Systems Guild Developer Templates

Minimal reusable starters for Guild members. Initial templates are `python-service` and `fastapi-service`; LLM, RAG, LangGraph, and MCP templates are deferred until a concrete application validates their shared patterns.

## Templates

- [Python service](python-service/README.md): packaging, Pydantic Settings, JSON logs, OpenTelemetry hooks, tests, and a digest-pinned non-root image.
- [FastAPI service](fastapi-service/README.md): validated API, liveness/readiness endpoints, JSON logs, request tracing, tests, and a Cloud Run-compatible container.

Both templates use Python 3.12–3.14, uv lockfiles, Ruff, Pytest, and the shared Python CI workflow. Model and cloud integrations are optional; tests run without secrets or network model calls. OTLP export is optional and disabled by default.

## Start a service

```sh
cd fastapi-service
uv sync --locked --all-groups
uv run pytest
uv run python -m guild_fastapi
curl --fail http://localhost:8080/healthz
```

See each template's README/runbook for Docker, configuration, deployment prerequisites, troubleshooting, and cleanup. The included GitHub workflow consumers use reviewed immutable shared-workflow commit `72ab4d47f7174a1b5b267514ab9a3701de855110`. Update this full SHA through review when adopting a later shared-workflow release.

## Security

- Never commit real `.env` files, credentials, model keys, project IDs, or service-account keys.
- Use Google Workload Identity Federation from GitHub only after the initial GCP bootstrap; no long-lived service-account keys.
- The Dockerfiles pin the Python image index digest and use a numeric non-root user.
- Cloud Run deployment remains gated on a protected GitHub environment, WIF, and separate approval to provision infrastructure.
