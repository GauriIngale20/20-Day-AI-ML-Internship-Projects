def test_valid_image(client, sample_image):
    """Test prediction using a valid JPEG image."""

    response = client.post(
        "/predict",
        files={
            "file": ("sample.jpg", sample_image, "image/jpeg")
        }
    )

    assert response.status_code == 200
    assert response.json()["filename"] == "sample.jpg"
    assert response.json()["image_width"] == 100


def test_invalid_file_type(client):
    """Test rejection of unsupported file types."""

    response = client.post(
        "/predict",
        files={
            "file": ("sample.txt", b"Hello World", "text/plain")
        }
    )

    assert response.status_code == 415


def test_invalid_image_content(client):
    """Test rejection of corrupted image content."""

    response = client.post(
        "/predict",
        files={
            "file": ("fake.jpg", b"not a valid image", "image/jpeg")
        }
    )

    assert response.status_code == 400


def test_empty_file(client):
    """Test rejection of an empty uploaded file."""

    response = client.post(
        "/predict",
        files={
            "file": ("empty.jpg", b"", "image/jpeg")
        }
    )

    assert response.status_code == 400


def test_model_response_shape(client, sample_image):
    """Validate the complete detection response structure."""

    response = client.post(
        "/predict",
        files={
            "file": ("sample.jpg", sample_image, "image/jpeg")
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data["filename"], str)
    assert isinstance(data["image_width"], int)
    assert isinstance(data["image_height"], int)
    assert isinstance(data["inference_time_ms"], (int, float))
    assert isinstance(data["total_detections"], int)
    assert isinstance(data["detections"], list)

    detection = data["detections"][0]

    assert detection["class_id"] == 0
    assert detection["class_name"] == "person"
    assert 0 <= detection["confidence"] <= 1

    assert set(detection["bbox"]) == {
        "x1", "y1", "x2", "y2"
    }


def test_empty_detection_result(
    client,
    sample_image,
    monkeypatch,
    empty_detection_response
):
    """Test API behavior when the model finds no objects."""

    from app import main as api

    monkeypatch.setattr(
        api,
        "run_inference",
        lambda model, image_bytes: empty_detection_response
    )

    response = client.post(
        "/predict",
        files={
            "file": ("empty_result.jpg", sample_image, "image/jpeg")
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_detections"] == 0
    assert data["detections"] == []
