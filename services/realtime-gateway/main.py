from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import structlog
import os
import json
from typing import List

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
    title="AI-Native Realtime Gateway",
    description="WebSocket communication service",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# WebSocket connection manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.rooms = {}  # room_name -> list of connections

    async def connect(self, websocket: WebSocket, room: str = "default"):
        await websocket.accept()
        self.active_connections.append(websocket)
        
        if room not in self.rooms:
            self.rooms[room] = []
        self.rooms[room].append(websocket)
        
        logger.info("WebSocket connected", room=room, total_connections=len(self.active_connections))

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
        
        # Remove from all rooms
        for room in self.rooms:
            if websocket in self.rooms[room]:
                self.rooms[room].remove(websocket)
        
        logger.info("WebSocket disconnected", total_connections=len(self.active_connections))

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str, room: str = "default"):
        if room in self.rooms:
            for connection in self.rooms[room]:
                try:
                    await connection.send_text(message)
                except:
                    # Remove dead connections
                    self.rooms[room].remove(connection)
                    self.active_connections.remove(connection)
        
        logger.info("Broadcasted message", room=room, message_length=len(message))

manager = ConnectionManager()

# Health check endpoint
@app.get("/health")
async def health_check():
    logger.info("Health check requested")
    return {
        "status": "healthy",
        "service": "realtime-gateway",
        "version": "1.0.0",
        "active_connections": len(manager.active_connections)
    }

# Connection status endpoint
@app.get("/v1/connections")
async def get_connections():
    logger.info("Getting connection status")
    return {
        "total_connections": len(manager.active_connections),
        "rooms": {room: len(connections) for room, connections in manager.rooms.items()}
    }

# WebSocket endpoint
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)
            
            logger.info("Received WebSocket message", message_type=message.get("type"))
            
            # Handle different message types
            if message.get("type") == "join_room":
                room = message.get("room", "default")
                # Reconnect to specific room
                manager.disconnect(websocket)
                await manager.connect(websocket, room)
                await manager.send_personal_message(
                    json.dumps({"type": "room_joined", "room": room}),
                    websocket
                )
            
            elif message.get("type") == "broadcast":
                room = message.get("room", "default")
                content = message.get("content", "")
                await manager.broadcast(
                    json.dumps({"type": "broadcast", "content": content}),
                    room
                )
            
            else:
                # Echo back for testing
                await manager.send_personal_message(
                    json.dumps({"type": "echo", "data": message}),
                    websocket
                )
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        logger.error("WebSocket error", error=str(e))
        manager.disconnect(websocket)

# Test broadcast endpoint
@app.post("/v1/broadcast")
async def broadcast_message(message: dict):
    logger.info("Broadcasting message", message_type=message.get("type"))
    room = message.get("room", "default")
    await manager.broadcast(json.dumps(message), room)
    return {"status": "broadcasted", "room": room}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
