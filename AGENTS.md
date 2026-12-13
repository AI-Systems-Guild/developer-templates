# Developer Templates Repository Guidance

- Keep templates minimal and independently runnable. Inspect existing files and behavior before edits.
- Use Python, FastAPI, Pydantic, uv, Ruff, and Pytest where the template needs them; avoid extra frameworks without a concrete use case.
- Commit a `uv.lock` and use `uv sync --locked`. Pin container base images by full digest and run containers as non-root.
- Do not commit credentials, `.env` files, real project IDs, or service-account keys. Example environment files may contain only inert placeholders/defaults.
- Keep AI/model/cloud calls optional and mockable. Local tests and evaluation fixtures must run offline without provider credentials.
- Include health/readiness behavior, structured logs, OpenTelemetry hooks with safe no-op defaults, and documented configuration.
- Consume shared workflows with a reviewed immutable commit SHA or release tag. Do not duplicate CI logic.
- Validate Ruff, Pytest, Docker build, actionlint/zizmor, and image scanning where network access permits. Report blocked checks distinctly.
- Document install/run/test/build commands, expected results, troubleshooting, deployment prerequisites, and cleanup.
