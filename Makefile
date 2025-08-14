.PHONY: up down logs ps seed test lint smoke-test clean

# Default target
all: up

# Start all services
up:
	docker-compose -f infra/docker/docker-compose.local.yml up -d

# Stop all services
down:
	docker-compose -f infra/docker/docker-compose.local.yml down

# View service logs
logs:
	docker-compose -f infra/docker/docker-compose.local.yml logs -f

# Show running containers
ps:
	docker-compose -f infra/docker/docker-compose.local.yml ps

# Seed sample data
seed:
	docker-compose -f infra/docker/docker-compose.local.yml exec data-service python scripts/seed_local_data.py

# Run all tests
test:
	docker-compose -f infra/docker/docker-compose.local.yml exec api-gateway pytest
	docker-compose -f infra/docker/docker-compose.local.yml exec agent-orchestrator pytest
	docker-compose -f infra/docker/docker-compose.local.yml exec model-service pytest
	docker-compose -f infra/docker/docker-compose.local.yml exec data-service pytest
	docker-compose -f infra/docker/docker-compose.local.yml exec telemetry-collector pytest
	docker-compose -f infra/docker/docker-compose.local.yml exec stream-worker pytest
	docker-compose -f infra/docker/docker-compose.local.yml exec realtime-gateway pytest

# Run linting
lint:
	docker-compose -f infra/docker/docker-compose.local.yml exec api-gateway black . --check
	docker-compose -f infra/docker/docker-compose.local.yml exec api-gateway isort . --check
	docker-compose -f infra/docker/docker-compose.local.yml exec api-gateway flake8
	docker-compose -f infra/docker/docker-compose.local.yml exec api-gateway mypy .

# Run smoke test
smoke-test:
	./scripts/smoke_test.sh

# Clean up everything
clean:
	docker-compose -f infra/docker/docker-compose.local.yml down -v
	docker system prune -f

# Build all images
build:
	docker-compose -f infra/docker/docker-compose.local.yml build

# Restart a specific service
restart-%:
	docker-compose -f infra/docker/docker-compose.local.yml restart $*

# Show logs for a specific service
logs-%:
	docker-compose -f infra/docker/docker-compose.local.yml logs -f $*
