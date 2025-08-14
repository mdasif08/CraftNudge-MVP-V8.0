from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import structlog
import os
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

# Configure structured logging
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.processors.JSONRenderer()
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()

app = FastAPI(
    title="AI-Native Telemetry Collector",
    description="Observability and monitoring service",
    version="1.0.0"
)

# Prometheus metrics
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status'])
REQUEST_LATENCY = Histogram('http_request_duration_seconds', 'HTTP request latency')
EVENT_COUNT = Counter('events_processed_total', 'Total events processed', ['event_type'])

# Pydantic models
class LogEvent(BaseModel):
    level: str
    message: str
    service: str
    timestamp: str
    metadata: dict = {}

class MetricEvent(BaseModel):
    name: str
    value: float
    labels: dict = {}
    timestamp: str

class TraceEvent(BaseModel):
    trace_id: str
    span_id: str
    service: str
    operation: str
    duration_ms: float

class CustomEvent(BaseModel):
    event_type: str
    data: dict
    timestamp: str

# Health check endpoint
@app.get("/health")
async def health_check():
    logger.info("Health check requested")
    REQUEST_COUNT.labels(method="GET", endpoint="/health", status="200").inc()
    return {
        "status": "healthy",
        "service": "telemetry-collector",
        "version": "1.0.0"
    }

# Prometheus metrics endpoint
@app.get("/metrics")
async def metrics():
    logger.info("Metrics requested")
    REQUEST_COUNT.labels(method="GET", endpoint="/metrics", status="200").inc()
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

# Telemetry ingestion endpoints
@app.post("/v1/ingest/logs")
async def ingest_logs(log_event: LogEvent):
    logger.info("Ingesting log event", level=log_event.level, service=log_event.service)
    REQUEST_COUNT.labels(method="POST", endpoint="/v1/ingest/logs", status="200").inc()
    EVENT_COUNT.labels(event_type="log").inc()
    
    # Mock log processing - in real implementation, this would store in database
    return {
        "status": "processed",
        "event_id": "log-123",
        "message": "Log event ingested successfully"
    }

@app.post("/v1/ingest/metrics")
async def ingest_metrics(metric_event: MetricEvent):
    logger.info("Ingesting metric event", name=metric_event.name, value=metric_event.value)
    REQUEST_COUNT.labels(method="POST", endpoint="/v1/ingest/metrics", status="200").inc()
    EVENT_COUNT.labels(event_type="metric").inc()
    
    # Mock metric processing - in real implementation, this would forward to Prometheus
    return {
        "status": "processed",
        "event_id": "metric-123",
        "message": "Metric event ingested successfully"
    }

@app.post("/v1/ingest/traces")
async def ingest_traces(trace_event: TraceEvent):
    logger.info("Ingesting trace event", trace_id=trace_event.trace_id, service=trace_event.service)
    REQUEST_COUNT.labels(method="POST", endpoint="/v1/ingest/traces", status="200").inc()
    EVENT_COUNT.labels(event_type="trace").inc()
    
    # Mock trace processing - in real implementation, this would forward to tracing system
    return {
        "status": "processed",
        "event_id": "trace-123",
        "message": "Trace event ingested successfully"
    }

@app.post("/v1/ingest/events")
async def ingest_events(custom_event: CustomEvent):
    logger.info("Ingesting custom event", event_type=custom_event.event_type)
    REQUEST_COUNT.labels(method="POST", endpoint="/v1/ingest/events", status="200").inc()
    EVENT_COUNT.labels(event_type=custom_event.event_type).inc()
    
    # Mock event processing - in real implementation, this would store in database
    return {
        "status": "processed",
        "event_id": "event-123",
        "message": "Custom event ingested successfully"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9091)
