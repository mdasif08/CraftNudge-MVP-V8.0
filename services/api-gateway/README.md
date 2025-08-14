# API Gateway Service

The API Gateway serves as the main entry point for all client requests, handling routing, authentication, rate limiting, and OpenAPI documentation.

## Features

- **Routing**: Routes requests to appropriate microservices
- **Authentication**: JWT token validation and OIDC integration
- **Rate Limiting**: Per-client and per-endpoint rate limiting
- **OpenAPI**: Auto-generated API documentation
- **Health Checks**: Service health monitoring
- **CORS**: Cross-origin resource sharing configuration

## API Endpoints

- `POST /v1/tasks` - Submit new tasks
- `GET /v1/tasks/{id}` - Get task details
- `GET /v1/agents/{id}/runs` - Get agent run history
- `POST /v1/auth/token` - Authentication endpoint
- `GET /health` - Health check
- `GET /docs` - OpenAPI documentation

## Configuration

Environment variables:
- `AUTH_PROVIDER`: Authentication provider (auth0, okta, cognito, azuread, stub)
- `RATE_LIMIT_PER_MINUTE`: Rate limiting configuration
- `CORS_ORIGINS`: Allowed CORS origins

## Development

```bash
# Run locally
uvicorn main:app --reload --port 8080

# Run tests
pytest

# Run linting
black .
isort .
flake8
mypy .
```
