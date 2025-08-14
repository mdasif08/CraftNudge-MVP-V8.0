from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import structlog
import os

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
    title="AI-Native Data Service",
    description="Centralized data management service",
    version="1.0.0"
)

# Pydantic models
class UserCreate(BaseModel):
    username: str
    email: str
    role: str = "user"

class UserResponse(BaseModel):
    id: str
    username: str
    email: str
    role: str

class AgentCreate(BaseModel):
    name: str
    type: str
    config: dict

class AgentResponse(BaseModel):
    id: str
    name: str
    type: str
    config: dict
    status: str

class TaskCreate(BaseModel):
    title: str
    description: str
    priority: str = "medium"

class TaskResponse(BaseModel):
    id: str
    title: str
    description: str
    priority: str
    status: str

# Health check endpoint
@app.get("/health")
async def health_check():
    logger.info("Health check requested")
    return {
        "status": "healthy",
        "service": "data-service",
        "version": "1.0.0"
    }

# User endpoints
@app.get("/v1/users")
async def list_users():
    logger.info("Listing users")
    # Mock user list - in real implementation, this would query database
    return {
        "users": [
            {
                "id": "user-1",
                "username": "admin",
                "email": "admin@example.com",
                "role": "admin"
            }
        ]
    }

@app.post("/v1/users", response_model=UserResponse)
async def create_user(user: UserCreate):
    logger.info("Creating user", username=user.username, email=user.email)
    
    # Mock user creation - in real implementation, this would save to database
    import uuid
    user_id = str(uuid.uuid4())
    
    return UserResponse(
        id=user_id,
        username=user.username,
        email=user.email,
        role=user.role
    )

@app.get("/v1/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    logger.info("Getting user", user_id=user_id)
    
    # Mock user retrieval - in real implementation, this would query database
    return UserResponse(
        id=user_id,
        username="sample_user",
        email="user@example.com",
        role="user"
    )

# Agent endpoints
@app.get("/v1/agents")
async def list_agents():
    logger.info("Listing agents")
    # Mock agent list - in real implementation, this would query database
    return {
        "agents": [
            {
                "id": "agent-1",
                "name": "Task Agent",
                "type": "task_processor",
                "config": {"max_tasks": 10},
                "status": "active"
            }
        ]
    }

@app.post("/v1/agents", response_model=AgentResponse)
async def create_agent(agent: AgentCreate):
    logger.info("Creating agent", name=agent.name, type=agent.type)
    
    # Mock agent creation - in real implementation, this would save to database
    import uuid
    agent_id = str(uuid.uuid4())
    
    return AgentResponse(
        id=agent_id,
        name=agent.name,
        type=agent.type,
        config=agent.config,
        status="active"
    )

# Task endpoints
@app.get("/v1/tasks")
async def list_tasks():
    logger.info("Listing tasks")
    # Mock task list - in real implementation, this would query database
    return {
        "tasks": [
            {
                "id": "task-1",
                "title": "Sample Task",
                "description": "This is a sample task",
                "priority": "medium",
                "status": "pending"
            }
        ]
    }

@app.post("/v1/tasks", response_model=TaskResponse)
async def create_task(task: TaskCreate):
    logger.info("Creating task", title=task.title, priority=task.priority)
    
    # Mock task creation - in real implementation, this would save to database
    import uuid
    task_id = str(uuid.uuid4())
    
    return TaskResponse(
        id=task_id,
        title=task.title,
        description=task.description,
        priority=task.priority,
        status="pending"
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8084)
