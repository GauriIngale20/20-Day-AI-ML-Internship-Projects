import base64
import gc
import time
from io import BytesIO

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from app.config import CONFIDENCE_THRESHOLD
from app.model_loader import load_model


IMAGE_SIZE = 320


def preprocess_image(image: Image.Image):
    """Resize and pad image while preserving its aspect ratio."""

    image = image.convert("RGB")
    original_width, original_height = image.size

    ratio = min(
        IMAGE_SIZE / original_width,
        IMAGE_SIZE / original_height
    )

    new_width = round(original_width * ratio)
    new_height = round(original_height * ratio)

    resized = image.resize(
        (new_width, new_height),
        Image.Resampling.BILINEAR
    )

    pad_width = IMAGE_SIZE - new_width
    pad_height = IMAGE_SIZE - new_height

    left = round(pad_width / 2 - 0.1)
    top = round(pad_height / 2 - 0.1)

    canvas = Image.new(
        "RGB",
        (IMAGE_SIZE, IMAGE_SIZE),
        (114, 114, 114)
    )

    canvas.paste(resized, (left, top))

    image_array = np.asarray(canvas, dtype=np.uint8)

    input_tensor = (
        image_array.astype(np.float32) / 255.0
    )

    input_tensor = np.transpose(
        input_tensor,
        (2, 0, 1)
    )[None, ...]

    return input_tensor, ratio, left, top, original_width, original_height


def detect_objects(image: Image.Image) -> dict:
    """Run object detection using ONNX Runtime."""

    session, class_names = load_model()

    input_tensor, ratio, pad_x, pad_y, original_width, original_height = (
        preprocess_image(image)
    )

    input_name = session.get_inputs()[0].name

    start_time = time.perf_counter()

    outputs = session.run(
        None,
        {input_name: input_tensor}
    )

    inference_time = time.perf_counter() - start_time

    predictions = outputs[0][0]

    detections = []

    # Extract detections from ONNX output:
    # x1, y1, x2, y2, confidence, class_id

    for prediction in predictions:

        x1, y1, x2, y2, confidence, class_id = prediction

        confidence = float(confidence)

        if confidence < CONFIDENCE_THRESHOLD:
            continue

        class_id = int(class_id)

        # Remove letterbox padding and restore original coordinates
        x1 = (float(x1) - pad_x) / ratio
        y1 = (float(y1) - pad_y) / ratio
        x2 = (float(x2) - pad_x) / ratio
        y2 = (float(y2) - pad_y) / ratio

        # Keep coordinates inside the original image
        x1 = max(0, min(x1, original_width))
        y1 = max(0, min(y1, original_height))
        x2 = max(0, min(x2, original_width))
        y2 = max(0, min(y2, original_height))

        detections.append({
            "class_id": class_id,
            "class_name": class_names.get(
                class_id,
                f"class_{class_id}"
            ),
            "confidence": round(confidence, 4),
            "confidence_percent": round(confidence * 100, 2),
            "bounding_box": [
                round(x1, 2),
                round(y1, 2),
                round(x2, 2),
                round(y2, 2)
            ]
        })

    # Draw detection boxes on the original image
    annotated_image = image.convert("RGB").copy()
    draw = ImageDraw.Draw(annotated_image)
    font = ImageFont.load_default()

    for detection in detections:

        x1, y1, x2, y2 = detection["bounding_box"]

        label = (
            f'{detection["class_name"]} '
            f'{detection["confidence_percent"]:.1f}%'
        )

        draw.rectangle(
            (x1, y1, x2, y2),
            outline=(0, 255, 0),
            width=2
        )

        text_box = draw.textbbox(
            (x1, y1),
            label,
            font=font
        )

        draw.rectangle(
            text_box,
            fill=(0, 255, 0)
        )

        draw.text(
            (x1, y1),
            label,
            fill=(0, 0, 0),
            font=font
        )

    # Encode annotated image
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

    del outputs, predictions, input_tensor
    del annotated_image, buffer

    gc.collect()

    return response

