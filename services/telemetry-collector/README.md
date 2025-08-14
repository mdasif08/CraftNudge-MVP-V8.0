# Telemetry Collector Service

The Telemetry Collector ingests logs, metrics, and traces from all services and the frontend, providing centralized observability for the entire system.

## Features

- **Log Ingestion**: Collects structured logs from all services
- **Metrics Collection**: Aggregates Prometheus metrics
- **Trace Collection**: Receives OpenTelemetry traces
- **Batch Processing**: Efficient batch writing to storage
- **Data Forwarding**: Forwards metrics to Prometheus
- **Audit Trail**: Persists security and operational events

## Data Types

- **Logs**: Structured JSON logs with trace IDs
- **Metrics**: Prometheus-formatted metrics
- **Traces**: OpenTelemetry trace data
- **Events**: Custom application events
- **Audit Events**: Security and compliance events

## API Endpoints

- `POST /v1/ingest/logs` - Ingest log data
- `POST /v1/ingest/metrics` - Ingest metrics
- `POST /v1/ingest/traces` - Ingest traces
- `POST /v1/ingest/events` - Ingest custom events
- `GET /v1/health` - Health check
- `GET /v1/metrics` - Prometheus metrics endpoint

## Storage

- **PostgreSQL**: Persistent storage for logs and events
- **Prometheus**: Time-series metrics storage
- **Redis**: Temporary caching and buffering

## Configuration

Environment variables:
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `PROMETHEUS_URL`: Prometheus push gateway URL
- `BATCH_SIZE`: Batch size for data processing
- `FLUSH_INTERVAL`: Data flush interval in seconds

## Development

```bash
# Run locally
uvicorn main:app --reload --port 9091

# Run tests
pytest

# Run linting
black .
isort .
flake8
mypy .
```
