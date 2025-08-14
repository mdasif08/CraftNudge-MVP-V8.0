# Model Service

The Model Service provides ML inference endpoints with support for scikit-learn, TensorFlow, and PyTorch models. It handles model loading, inference, and model management.

## Features

- **ML Inference**: Provides inference endpoints for various ML models
- **Model Management**: Handles model loading, versioning, and updates
- **Batch Processing**: Supports batch inference for multiple inputs
- **Model Registry**: Integrates with MLflow for model versioning
- **Performance Monitoring**: Tracks inference latency and accuracy
- **A/B Testing**: Supports model A/B testing capabilities

## Supported Frameworks

- **scikit-learn**: Traditional ML models
- **TensorFlow**: Deep learning models
- **PyTorch**: Deep learning models
- **ONNX**: Cross-platform model format

## API Endpoints

- `POST /v1/models/{model_id}/predict` - Single prediction
- `POST /v1/models/{model_id}/predict-batch` - Batch prediction
- `GET /v1/models` - List available models
- `GET /v1/models/{model_id}` - Get model metadata
- `POST /v1/models/{model_id}/load` - Load model into memory
- `GET /health` - Health check

## Configuration

Environment variables:
- `MODEL_REGISTRY_URL`: MLflow registry URL
- `MODEL_CACHE_DIR`: Directory for model caching
- `MAX_BATCH_SIZE`: Maximum batch size for inference
- `GPU_ENABLED`: Enable GPU acceleration (if available)

## Development

```bash
# Run locally
uvicorn main:app --reload --port 8083

# Run tests
pytest

# Run linting
black .
isort .
flake8
mypy .
```
