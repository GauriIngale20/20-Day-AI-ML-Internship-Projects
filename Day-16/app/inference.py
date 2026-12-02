import time
from io import BytesIO

from PIL import Image
from ultralytics import YOLO


def run_inference(model: YOLO, image_bytes: bytes) -> dict:
    """Run YOLO inference on uploaded image bytes."""

    # Convert uploaded bytes into an image
    with Image.open(BytesIO(image_bytes)) as uploaded_image:
        image = uploaded_image.convert("RGB")

    image_width, image_height = image.size

    # Run prediction and measure inference time
    start_time = time.perf_counter()
    results = model.predict(
        source=image,
        conf=0.25,
        verbose=False
    )
    inference_time_ms = (time.perf_counter() - start_time) * 1000

    detections = []

    for result in results:
        if result.boxes is None:
            continue

        for box in result.boxes:
            class_id = int(box.cls[0].item())
            confidence = float(box.conf[0].item())
            x1, y1, x2, y2 = box.xyxy[0].tolist()

            detections.append({
                "class_id": class_id,
                "class_name": str(model.names[class_id]),
                "confidence": confidence,
                "bbox": {
                    "x1": float(x1),
                    "y1": float(y1),
                    "x2": float(x2),
                    "y2": float(y2)
                }
            })

    return {
        "image_width": image_width,
        "image_height": image_height,
        "inference_time_ms": round(inference_time_ms, 2),
        "total_detections": len(detections),
        "detections": detections
    }
