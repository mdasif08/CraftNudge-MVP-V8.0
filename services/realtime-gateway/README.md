# Realtime Gateway Service

The Realtime Gateway provides WebSocket connections and real-time communication between the backend services and frontend clients using Socket.io.

## Features

- **WebSocket Management**: Handles WebSocket connections and disconnections
- **Real-time Updates**: Broadcasts events to connected clients
- **Room Management**: Organizes clients into rooms for targeted messaging
- **Authentication**: Validates WebSocket connections
- **Event Broadcasting**: Publishes events from Kafka to connected clients
- **Connection Monitoring**: Tracks active connections and performance

## API Endpoints

- WebSocket endpoint: `/ws`
- Health check: `GET /health`
- Connection status: `GET /v1/connections`

## Configuration

Environment variables:
- `KAFKA_BOOTSTRAP_SERVERS`: Kafka connection string
- `CORS_ORIGINS`: Allowed CORS origins
- `MAX_CONNECTIONS`: Maximum concurrent connections
