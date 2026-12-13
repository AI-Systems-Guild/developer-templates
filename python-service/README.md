# Python Service Template

Minimal packaging, configuration, structured logging, OpenTelemetry hooks, tests, and a non-root container. It has no model or cloud SDK dependency and runs locally without credentials.

## Requirements

- Python 3.12–3.14.
- uv 0.13.15 or a newer compatible version. `uv.lock` records the resolved package set; update dependencies through a reviewed lock refresh.
- Docker for container builds.

## Local development

```sh
cd python-service
uv sync --locked --all-groups
uv run ruff check .
uv run ruff format --check .
uv run pytest
uv run python -m guild_service
```

Expected: lint and tests pass; the service command emits a JSON `service_started` log line. Copy `.env.example` to a local ignored `.env` only if needed; do not add secrets to it. Settings use the `GUILD_` environment prefix.

## Configuration and observability

- `GUILD_SERVICE_NAME`, `GUILD_LOG_LEVEL`, `GUILD_OTEL_ENABLED`, and optional `GUILD_OTLP_ENDPOINT` configure the example.
- Structured logs are JSON on stdout. Avoid passwords, prompts, tokens, and personal data in log fields.
- OpenTelemetry tracing is no-op by default. Setting `GUILD_OTEL_ENABLED=true` without an endpoint writes development spans to stdout. For OTLP/HTTP, install `uv sync --extra otlp-http` and set `GUILD_OTLP_ENDPOINT` to a trusted collector.
- The template initializes a tracer and demonstrates a span. Add application-specific spans and metric instruments where useful.

## Container

```sh
docker build -t guild-python-service:dev .
docker run --rm --read-only --tmpfs /tmp --user 10001:10001 -e GUILD_SERVICE_NAME=guild-python-service guild-python-service:dev
```

The image uses a digest-pinned Python 3.12 Alpine base, a locked uv install, and a non-root user. Alpine uses musl; choose a compatible base and rerun vulnerability scans if a native dependency does not publish a musllinux wheel. The container is a starter process example; add an HTTP server only when the workload needs one.

## CI and security

The repository workflow consumes the shared Python CI by reviewed immutable commit SHA. CI requires `uv.lock`, runs Ruff and Pytest, and has no cloud/model credentials. Review the Docker image with the shared build/Trivy/SBOM workflow before publication. No Artifact Registry push or Cloud Run deployment is configured here.

## Troubleshooting and cleanup

- If uv reports a stale lock, run `uv lock`, review the diff, then rerun all checks.
- If an optional native dependency fails on Alpine, choose a compatible wheel/base and scan it; do not install compilers in the runtime image.
- Stop the local process with Ctrl-C. Remove the local test image with `docker image rm guild-python-service:dev` when finished.
