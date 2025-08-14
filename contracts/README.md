# API Contracts & Schemas

This directory contains all API contracts, event schemas, and data models for the AI-Native system.

## Structure

```
contracts/
├── api/              # OpenAPI specifications
├── events/           # Event schemas (JSON/Avro)
├── models/           # Shared data models
└── README.md         # This file
```

## API Contracts

- **OpenAPI 3.0** specifications for all REST endpoints
- **Pydantic models** for request/response validation
- **Example payloads** for testing and documentation

## Event Schemas

- **JSON Schema** definitions for Kafka events
- **Avro schemas** for structured event streaming
- **Event versioning** and backward compatibility

## Kafka Topics

- `tasks.submitted.v1` - New task submissions
- `agents.planned.v1` - Agent planning events
- `agents.actioned.v1` - Agent execution events
- `interventions.completed.v1` - Human intervention events
- `telemetry.events.v1` - Telemetry data events
