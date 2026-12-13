# FastAPI Template Runbook

## Local

```sh
cd fastapi-service
uv sync --locked --all-groups
uv run ruff check .
uv run ruff format --check .
uv run pytest
uv run python -m guild_fastapi
```

Expected: `/healthz` and `/readyz` return `{"status":"ok"}` and `{"status":"ready"}`; `POST /v1/greeting` accepts a non-blank name. The service listens on `GUILD_PORT` (default 8080).

## Container

```sh
docker build -t guild-fastapi-service:dev .
docker run --rm --read-only --tmpfs /tmp --user 10001:10001 -p 8080:8080 guild-fastapi-service:dev
curl --fail http://localhost:8080/healthz
```

Image base is pinned by digest, dependencies come from `uv.lock`, and the runtime runs non-root. This example uses Alpine/musl; review native dependency wheel compatibility and Trivy findings whenever dependencies or the base digest changes.

## Cloud Run readiness

The container binds `0.0.0.0` and the Cloud Run `PORT`/`GUILD_PORT` setting. The shared Cloud Run workflow expects a digest-pinned Artifact Registry image, preconfigured protected GitHub environment, WIF provider, deployer and runtime identities, and a private `/healthz` request. No project ID or credentials are included in this template. Do not run a deploy until account onboarding and separate provisioning approval.

## Cleanup

Stop the local process with Ctrl-C and remove the image with `docker image rm guild-fastapi-service:dev`.
