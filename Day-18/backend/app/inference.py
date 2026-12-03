import base64
import gc
import time
from io import BytesIO

from PIL import Image

from app.config import CONFIDENCE_THRESHOLD
from app.model_loader import load_model


def detect_objects(image: Image.Image) -> dict:
    """
    Run memory-optimized YOLO object detection.
    """

    model = load_model()

    # Convert image to RGB
    image = image.convert("RGB")

    # Reduce large image dimensions to save memory
    image.thumbnail((640, 640), Image.Resampling.BILINEAR)

    # Run lightweight CPU inference
    start_time = time.perf_counter()

    results = model.predict(
        source=image,
        conf=CONFIDENCE_THRESHOLD,
        imgsz=320,
        device="cpu",
        max_det=30,
        verbose=False,
        save=False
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
    annotated_array = result.plot(line_width=1)

    annotated_image = Image.fromarray(
        annotated_array[:, :, ::-1].copy()
    )

    # Encode image with reduced JPEG quality
    buffer = BytesIO()

    annotated_image.save(
        buffer,
        format="JPEG",
        quality=70,
        optimize=True
    )

    annotated_base64 = base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")

    response = {
        "success": True,
        "total_objects": len(detections),
        "inference_time": round(inference_time, 4),
        "inference_time_ms": round(inference_time * 1000, 2),
        "detections": detections,
        "annotated_image": (
            f"data:image/jpeg;base64,{annotated_base64}"
        )
    }

    # Release temporary image and inference data
    del results
    del result
    del annotated_array
    del annotated_image
    del buffer

    gc.collect()

    return response

