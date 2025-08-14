# Data Service

The Data Service provides CRUD operations for all system entities, manages database connections, and handles data migrations. It serves as the central data layer for the microservices architecture.

## Features

- **CRUD Operations**: Full CRUD for all system entities
- **Database Management**: PostgreSQL with SQLAlchemy ORM
- **Migrations**: Alembic-based database migrations
- **Connection Pooling**: Efficient database connection management
- **Audit Logging**: Tracks all data modifications
- **Data Validation**: Pydantic-based input validation

## Core Entities

- **Users**: User accounts and profiles
- **Agents**: Agent configurations and metadata
- **Tasks**: Task definitions and status
- **Agent Runs**: Execution history and results
- **Audit Events**: Security and data modification logs
- **Telemetry Events**: System metrics and events

## API Endpoints

- `GET /v1/users` - List users
- `POST /v1/users` - Create user
- `GET /v1/users/{id}` - Get user details
- `PUT /v1/users/{id}` - Update user
- `DELETE /v1/users/{id}` - Delete user
- `GET /v1/agents` - List agents
- `POST /v1/agents` - Create agent
- `GET /v1/tasks` - List tasks
- `POST /v1/tasks` - Create task
- `GET /health` - Health check

## Database Schema

The service manages the following core tables:
- `users`, `service_accounts`, `roles`, `permissions`
- `agents`, `agent_runs`, `agent_tools`, `agent_events`
- `tasks`, `task_events`, `attachments`
- `audit_events`, `telemetry_events`

## Configuration

Environment variables:
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `MIGRATION_DIR`: Alembic migrations directory
- `AUDIT_ENABLED`: Enable audit logging

## Development

```bash
# Run locally
uvicorn main:app --reload --port 8084

# Run migrations
alembic upgrade head

# Run tests
pytest

# Run linting
black .
isort .
flake8
mypy .
```
