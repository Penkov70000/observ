# otel_config.py
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.instrumentation.requests import RequestsInstrumentor

def init_tracer(service_name: str):
    resource = Resource(attributes={"service.name": service_name})
    provider = TracerProvider(resource=resource)
    processor = BatchSpanProcessor(
        OTLPSpanExporter(endpoint="http://otel-collector:4318/v1/traces") #   имя сервиса из Docker Compose
    )
    provider.add_span_processor(processor)
    trace.set_tracer_provider(provider)

    # Инструментируем HTTP-клиенты (чтобы исходящие запросы имели traceparent)
    RequestsInstrumentor().instrument()