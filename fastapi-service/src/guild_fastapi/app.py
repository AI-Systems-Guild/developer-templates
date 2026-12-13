import logging
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, HTTPException, Request
from opentelemetry.trace import Status, StatusCode
from pydantic import BaseModel, Field

from guild_fastapi.config import Settings, get_settings
from guild_fastapi.logging import configure_logging
from guild_fastapi.observability import configure_tracing

logger = logging.getLogger("guild_fastapi")


class GreetingRequest(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=80)]


class GreetingResponse(BaseModel):
    message: str


def create_app(settings: Settings | None = None) -> FastAPI:
    selected_settings = settings or get_settings()
    configure_logging(selected_settings.log_level)
    tracer, shutdown_tracing = configure_tracing(
        selected_settings.service_name,
        selected_settings.otel_enabled,
        selected_settings.otlp_endpoint,
    )

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        yield
        shutdown_tracing()

    app = FastAPI(title=selected_settings.service_name, lifespan=lifespan)

    @app.middleware("http")
    async def trace_http_request(request: Request, call_next):
        with tracer.start_as_current_span("http.server.request") as span:
            span.set_attribute("http.request.method", request.method)
            span.set_attribute("url.path", request.url.path)
            try:
                response = await call_next(request)
            except Exception as error:
                span.record_exception(error)
                span.set_status(Status(StatusCode.ERROR))
                logger.exception("request_failed", extra={"path": request.url.path})
                raise
            span.set_attribute("http.response.status_code", response.status_code)
            return response

    @app.get("/healthz", include_in_schema=False)
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/readyz", include_in_schema=False)
    async def ready() -> dict[str, str]:
        return {"status": "ready"}

    @app.post("/v1/greeting", response_model=GreetingResponse)
    async def greeting(payload: GreetingRequest) -> GreetingResponse:
        name = payload.name.strip()
        if not name:
            raise HTTPException(status_code=422, detail="name must not be blank")
        logger.info("greeting_requested", extra={"name_length": len(name)})
        return GreetingResponse(message=f"Hello, {name}!")

    return app


app = create_app()
