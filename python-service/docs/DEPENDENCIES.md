# Python Service Dependency Decisions

The template starts with Pydantic Settings, OpenTelemetry API/SDK, Ruff, and Pytest. OTLP/HTTP export is optional so a fresh checkout has no telemetry endpoint or exporter requirement. FastAPI, LangChain, provider SDKs, databases, and model libraries belong in workload-specific templates or application repositories, not the generic service base.

Version ranges are constrained in `pyproject.toml` and exact artifacts are captured in `uv.lock`. Refresh the lock after reviewing release notes, Python compatibility, security advisories, and package provenance. Container builds pin the uv version and Python base image digest.
