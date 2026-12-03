import base64
import time
from io import BytesIO

from PIL import Image

from app.config import CONFIDENCE_THRESHOLD
from app.model_loader import load_model


def detect_objects(image: Image.Image) -> dict:
    """
    Run YOLO object detection on an uploaded PIL image.
    Return detections, annotated image and inference time.
    """

    model = load_model()

    # Convert image to RGB
    image = image.convert("RGB")

    # Run YOLO inference
    start_time = time.perf_counter()

    results = model.predict(
        source=image,
        conf=CONFIDENCE_THRESHOLD,
        verbose=False
    )

    inference_time = time.perf_counter() - start_time

    result = results[0]

    # Extract detected objects
    detections = []

    if result.boxes is not None:
        for box in result.boxes:
            class_id = int(box.cls[0].item())
            confidence = float(box.conf[0].item())

            detections.append({
                "class_id": class_id,
                "class_name": result.names[class_id],
                "confidence": round(confidence, 4),
                "confidence_percent": round(confidence * 100, 2),
                "bounding_box": [
                    round(float(value), 2)
                    for value in box.xyxy[0].tolist()
                ]
            })

    # Generate annotated image
    annotated_array = result.plot()
    annotated_image = Image.fromarray(annotated_array[:, :, ::-1])

    # Encode annotated image as base64
    buffer = BytesIO()
    annotated_image.save(buffer, format="JPEG", quality=90)

    annotated_base64 = base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")

    return {
        "success": True,
        "total_objects": len(detections),
        "inference_time": round(inference_time, 4),
        "inference_time_ms": round(inference_time * 1000, 2),
        "detections": detections,
        "annotated_image": f"data:image/jpeg;base64,{annotated_base64}"
    }
