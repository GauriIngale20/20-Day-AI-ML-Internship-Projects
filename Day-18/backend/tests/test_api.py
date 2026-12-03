from io import BytesIO

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def create_test_image():
    """Create a small valid image for API testing."""
    image = Image.new("RGB", (320, 240), color="white")
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    buffer.seek(0)
    return buffer


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["model_loaded"] is True


def test_predict_valid_image(client):
    image = create_test_image()

    response = client.post(
        "/predict",
        files={"file": ("test.jpg", image, "image/jpeg")},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["success"] is True
    assert "total_objects" in data
    assert "detections" in data
    assert "inference_time_ms" in data
    assert data["annotated_image"].startswith("data:image/jpeg;base64,")


def test_predict_invalid_format(client):
    response = client.post(
        "/predict",
        files={"file": ("test.txt", b"invalid content", "text/plain")},
    )

    assert response.status_code == 400


def test_predict_empty_file(client):
    response = client.post(
        "/predict",
        files={"file": ("empty.jpg", b"", "image/jpeg")},
    )

    assert response.status_code == 400
