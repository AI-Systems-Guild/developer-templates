from guild_service.observability import configure_tracing


def test_tracing_is_noop_by_default() -> None:
    tracer, shutdown = configure_tracing("test-service", enabled=False)

    with tracer.start_as_current_span("test.span"):
        pass

    shutdown()
