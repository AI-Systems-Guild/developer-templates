import logging

from guild_service.config import get_settings
from guild_service.logging import configure_logging
from guild_service.observability import configure_tracing


def main() -> None:
    settings = get_settings()
    configure_logging(settings.log_level)
    logger = logging.getLogger(settings.service_name)
    tracer, shutdown_tracing = configure_tracing(
        settings.service_name,
        settings.otel_enabled,
        settings.otlp_endpoint,
    )
    try:
        with tracer.start_as_current_span("service.start"):
            logger.info("service_started", extra={"service_name": settings.service_name})
    finally:
        shutdown_tracing()


if __name__ == "__main__":
    main()
