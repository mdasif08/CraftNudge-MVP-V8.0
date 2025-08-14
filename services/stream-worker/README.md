# Stream Worker Service

The Stream Worker processes asynchronous tasks, handles Kafka/RabbitMQ message consumption, and executes scheduled jobs. It provides the background processing capabilities for the system.

## Features

- **Message Processing**: Consumes messages from Kafka/RabbitMQ
- **Async Task Execution**: Handles long-running background tasks
- **Scheduled Jobs**: Executes time-based scheduled tasks
- **Retry Logic**: Implements exponential backoff for failed tasks
- **Dead Letter Queues**: Handles failed message processing
- **Resource Management**: Efficient resource utilization

## Message Types

- **Task Events**: Task submission, completion, and failure events
- **Agent Events**: Agent planning, execution, and status events
- **System Events**: System health, maintenance, and operational events
- **User Events**: User activity and interaction events

## Kafka Topics

- `tasks.submitted.v1` - New task submissions
- `agents.planned.v1` - Agent planning events
- `agents.actioned.v1` - Agent execution events
- `interventions.completed.v1` - Human intervention events
- `telemetry.events.v1` - Telemetry data events

## Configuration

Environment variables:
- `KAFKA_BOOTSTRAP_SERVERS`: Kafka connection string
- `RABBITMQ_URL`: RabbitMQ connection string (alternative)
- `MQ_IMPL`: Message queue implementation (kafka/rabbit)
- `WORKER_CONCURRENCY`: Number of concurrent workers
- `MAX_RETRIES`: Maximum retry attempts for failed tasks

## Development

```bash
# Run locally
python main.py

# Run tests
pytest

# Run linting
black .
isort .
flake8
mypy .
```
