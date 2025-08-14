#!/bin/bash

# AI-Native System Development Bootstrap Script

set -e

echo "🚀 Bootstrapping AI-Native System Development Environment"

# Check prerequisites
echo "📋 Checking prerequisites..."

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11+ first."
    exit 1
fi

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+ first."
    exit 1
fi

echo "✅ Prerequisites check passed"

# Create environment file
echo "🔧 Creating environment configuration..."
if [ ! -f .env.local ]; then
    cat > .env.local << EOF
# Database Configuration
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ai_native
REDIS_URL=redis://localhost:6379

# Message Queue Configuration
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
MQ_IMPL=kafka

# Service URLs
API_GATEWAY_URL=http://localhost:8080
MODEL_SERVICE_URL=http://localhost:8083
DATA_SERVICE_URL=http://localhost:8084
TELEMETRY_COLLECTOR_URL=http://localhost:9091
REALTIME_GATEWAY_URL=ws://localhost:8081

# Authentication
AUTH_PROVIDER=stub
JWT_SECRET=your-secret-key-here

# Observability
LOG_LEVEL=INFO
PROMETHEUS_URL=http://localhost:9090
GRAFANA_URL=http://localhost:3000

# Frontend
REACT_APP_API_URL=http://localhost:8080
REACT_APP_WS_URL=ws://localhost:8081
EOF
    echo "✅ Created .env.local"
else
    echo "ℹ️  .env.local already exists"
fi

# Install Python dependencies
echo "🐍 Installing Python dependencies..."
python3 -m pip install --upgrade pip
python3 -m pip install -e ".[dev]"

# Install pre-commit hooks
echo "🔧 Installing pre-commit hooks..."
pre-commit install

# Create necessary directories
echo "📁 Creating directory structure..."
mkdir -p logs
mkdir -p data
mkdir -p tmp

# Set up Git hooks
echo "🔧 Setting up Git hooks..."
if [ -d .git ]; then
    git config core.hooksPath .githooks
    chmod +x .githooks/*
    echo "✅ Git hooks configured"
else
    echo "ℹ️  Not a Git repository, skipping Git hooks"
fi

echo "🎉 Bootstrap completed successfully!"
echo ""
echo "Next steps:"
echo "1. Start the system: make up"
echo "2. Check service status: make ps"
echo "3. View logs: make logs"
echo "4. Run tests: make test"
echo "5. Access the system:"
echo "   - Frontend: http://localhost:3000"
echo "   - API Gateway: http://localhost:8080"
echo "   - Grafana: http://localhost:3001 (admin/admin)"
echo "   - Prometheus: http://localhost:9090"
