import pytest
from pydantic import ValidationError

from app.schemas import (
    BoundingBox,
    Detection,
    PredictionResponse,
)


def test_bounding_box_schema():
    bbox = BoundingBox(
        x1=10,
        y1=20,
        x2=100,
        y2=120
    )

    assert bbox.x1 == 10
    assert bbox.y2 == 120


def test_detection_schema():
    detection = Detection(
        class_id=0,
        class_name="person",
        confidence=0.95,
        bbox=BoundingBox(
            x1=10,
            y1=20,
            x2=100,
            y2=120
        )
    )

    assert detection.class_name == "person"
    assert detection.confidence == 0.95


def test_invalid_confidence():
    with pytest.raises(ValidationError):
        Detection(
            class_id=0,
            class_name="person",
            confidence=1.5,
            bbox=BoundingBox(
                x1=10,
                y1=20,
                x2=100,
                y2=120
            )
        )


def test_prediction_response_schema():
    response = PredictionResponse(
        filename="sample.jpg",
        image_width=640,
        image_height=480,
        inference_time_ms=120.5,
        total_detections=0,
        detections=[]
    )

    assert response.filename == "sample.jpg"
    assert response.total_detections == 0
