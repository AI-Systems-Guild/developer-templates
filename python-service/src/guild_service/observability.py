from collections.abc import Callable

from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter


def configure_tracing(
    service_name: str,
    enabled: bool,
    otlp_endpoint: str | None = None,
) -> tuple[trace.Tracer, Callable[[], None]]:
    """Configure optional tracing; default behavior is OpenTelemetry's no-op provider."""
    if not enabled:
        return trace.get_tracer(service_name), lambda: None

    provider = TracerProvider(resource=Resource.create({"service.name": service_name}))
    if otlp_endpoint:
        try:
            from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
        except ImportError as error:
            raise RuntimeError(
                "Install the 'otlp-http' extra to export traces to an OTLP endpoint."
            ) from error
        exporter = OTLPSpanExporter(endpoint=otlp_endpoint)
    else:
        exporter = ConsoleSpanExporter()

    provider.add_span_processor(BatchSpanProcessor(exporter))
    trace.set_tracer_provider(provider)
    return provider.get_tracer(service_name), provider.shutdown
