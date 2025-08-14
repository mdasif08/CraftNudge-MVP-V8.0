# Agent Orchestrator Service

The Agent Orchestrator manages autonomous agents, handling planning, action execution, and tool routing. It coordinates the execution of agent workflows and manages the lifecycle of agent runs.

## Features

- **Agent Planning**: Creates execution plans for tasks
- **Tool Routing**: Routes agent actions to appropriate tools
- **Workflow Management**: Manages agent run lifecycle
- **State Management**: Tracks agent execution state
- **Event Publishing**: Publishes agent events to Kafka
- **Retry Logic**: Handles failed actions with retry mechanisms

## Core Components

- **Planner**: Creates execution plans for incoming tasks
- **Executor**: Executes planned actions
- **Tool Registry**: Manages available tools and their interfaces
- **State Store**: Persists agent execution state
- **Event Bus**: Publishes events to messaging system

## API Endpoints

- `POST /v1/agents/plan` - Create execution plan
- `POST /v1/agents/execute` - Execute agent actions
- `GET /v1/agents/{id}/status` - Get agent status
- `POST /v1/agents/{id}/cancel` - Cancel agent execution
- `GET /health` - Health check

## Configuration

Environment variables:
- `KAFKA_BOOTSTRAP_SERVERS`: Kafka connection string
- `MODEL_SERVICE_URL`: URL for model service
- `DATA_SERVICE_URL`: URL for data service
- `MAX_RETRIES`: Maximum retry attempts for failed actions

## Development

```bash
# Run locally
uvicorn main:app --reload --port 8082

# Run tests
pytest

# Run linting
black .
isort .
flake8
mypy .
```
