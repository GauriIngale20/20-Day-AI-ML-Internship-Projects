from io import BytesIO

from fastapi.testclient import TestClient
from PIL import Image

from app import main as api


def create_test_image():
    """Create a small valid JPEG image for testing."""
    image = Image.new("RGB", (100, 100), color="white")
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    return buffer.getvalue()


def setup_client(monkeypatch):
    """Use a dummy model to avoid loading YOLO during API tests."""
    monkeypatch.setattr(api, "load_model", lambda: object())

    monkeypatch.setattr(
        api,
        "run_inference",
        lambda model, image_bytes: {
            "image_width": 100,
            "image_height": 100,
            "inference_time_ms": 10.0,
            "total_detections": 0,
            "detections": []
        }
    )

    return TestClient(api.app)


def test_health_endpoint(monkeypatch):
    with setup_client(monkeypatch) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["model_loaded"] is True


def test_valid_image_prediction(monkeypatch):
    with setup_client(monkeypatch) as client:
        response = client.post(
            "/predict",
            files={
                "file": (
                    "sample.jpg",
                    create_test_image(),
                    "image/jpeg"
                )
            }
        )

    assert response.status_code == 200
    assert response.json()["filename"] == "sample.jpg"
    assert response.json()["total_detections"] == 0


def test_unsupported_file_type(monkeypatch):
    with setup_client(monkeypatch) as client:
        response = client.post(
            "/predict",
            files={
                "file": ("sample.txt", b"hello", "text/plain")
            }
        )

    assert response.status_code == 415


def test_invalid_image_content(monkeypatch):
    with setup_client(monkeypatch) as client:
        response = client.post(
            "/predict",
            files={
                "file": ("fake.jpg", b"not an image", "image/jpeg")
            }
        )

    assert response.status_code == 400


def test_empty_file(monkeypatch):
    with setup_client(monkeypatch) as client:
        response = client.post(
            "/predict",
            files={
                "file": ("empty.jpg", b"", "image/jpeg")
            }
        )

    assert response.status_code == 400


def test_file_size_limit(monkeypatch):
    large_file = b"x" * (10 * 1024 * 1024 + 1)

    with setup_client(monkeypatch) as client:
        response = client.post(
            "/predict",
            files={
                "file": ("large.jpg", large_file, "image/jpeg")
            }
        )

    assert response.status_code == 413
