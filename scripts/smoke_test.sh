#!/bin/bash

# AI-Native System Smoke Test

set -e

echo "🧪 Running AI-Native System Smoke Test"

# Wait for services to be ready
echo "⏳ Waiting for services to be ready..."
sleep 30

# Test API Gateway health
echo "🔍 Testing API Gateway health..."
if curl -f http://localhost:8080/health > /dev/null 2>&1; then
    echo "✅ API Gateway is healthy"
else
    echo "❌ API Gateway health check failed"
    exit 1
fi

# Test Data Service health
echo "🔍 Testing Data Service health..."
if curl -f http://localhost:8084/health > /dev/null 2>&1; then
    echo "✅ Data Service is healthy"
else
    echo "❌ Data Service health check failed"
    exit 1
fi

# Test Model Service health
echo "🔍 Testing Model Service health..."
if curl -f http://localhost:8083/health > /dev/null 2>&1; then
    echo "✅ Model Service is healthy"
else
    echo "❌ Model Service health check failed"
    exit 1
fi

# Test Telemetry Collector health
echo "🔍 Testing Telemetry Collector health..."
if curl -f http://localhost:9091/health > /dev/null 2>&1; then
    echo "✅ Telemetry Collector is healthy"
else
    echo "❌ Telemetry Collector health check failed"
    exit 1
fi

# Test Prometheus
echo "🔍 Testing Prometheus..."
if curl -f http://localhost:9090/-/healthy > /dev/null 2>&1; then
    echo "✅ Prometheus is healthy"
else
    echo "❌ Prometheus health check failed"
    exit 1
fi

# Test Grafana
echo "🔍 Testing Grafana..."
if curl -f http://localhost:3000/api/health > /dev/null 2>&1; then
    echo "✅ Grafana is healthy"
else
    echo "❌ Grafana health check failed"
    exit 1
fi

# Test basic API functionality
echo "🔍 Testing basic API functionality..."

# Test task creation
echo "📝 Testing task creation..."
TASK_RESPONSE=$(curl -s -X POST http://localhost:8080/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Task",
    "description": "Smoke test task",
    "priority": "medium"
  }')

if echo "$TASK_RESPONSE" | grep -q "id"; then
    echo "✅ Task creation successful"
    TASK_ID=$(echo "$TASK_RESPONSE" | grep -o '"id":"[^"]*"' | cut -d'"' -f4)
else
    echo "❌ Task creation failed"
    echo "Response: $TASK_RESPONSE"
    exit 1
fi

# Test task retrieval
echo "📖 Testing task retrieval..."
if curl -f http://localhost:8080/v1/tasks/$TASK_ID > /dev/null 2>&1; then
    echo "✅ Task retrieval successful"
else
    echo "❌ Task retrieval failed"
    exit 1
fi

echo "🎉 All smoke tests passed!"
echo ""
echo "System is ready for development:"
echo "- Frontend: http://localhost:3000"
echo "- API Gateway: http://localhost:8080"
echo "- Grafana: http://localhost:3000 (admin/admin)"
echo "- Prometheus: http://localhost:9090"
