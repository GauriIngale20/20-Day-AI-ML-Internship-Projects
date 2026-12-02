import sys
from pathlib import Path
from io import BytesIO

import pytest
from fastapi.testclient import TestClient
from PIL import Image

# Add Day-16 to Python path.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DAY16_PATH = PROJECT_ROOT / "Day-16"

if str(DAY16_PATH) not in sys.path:
    sys.path.insert(0, str(DAY16_PATH))

from app import main as api


@pytest.fixture
def sample_image():
    """Create a valid JPEG image for testing."""
    image = Image.new("RGB", (100, 100), color="white")
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    return buffer.getvalue()


@pytest.fixture
def mock_detection_response():
    """Return a sample response containing one detection."""
    return {
        "image_width": 100,
        "image_height": 100,
        "inference_time_ms": 12.5,
        "total_detections": 1,
        "detections": [
            {
                "class_id": 0,
                "class_name": "person",
                "confidence": 0.95,
                "bbox": {
                    "x1": 10.0,
                    "y1": 20.0,
                    "x2": 80.0,
                    "y2": 90.0
                }
            }
        ]
    }


@pytest.fixture
def client(monkeypatch, mock_detection_response):
    """Create a test client without loading the real YOLO model."""
    monkeypatch.setattr(api, "load_model", lambda: object())

    monkeypatch.setattr(
        api,
        "run_inference",
        lambda model, image_bytes: mock_detection_response
    )

    with TestClient(api.app) as test_client:
        yield test_client


@pytest.fixture
def empty_detection_response():
    """Return a valid response with zero detections."""
    return {
        "image_width": 100,
        "image_height": 100,
        "inference_time_ms": 8.5,
        "total_detections": 0,
        "detections": []
    }
