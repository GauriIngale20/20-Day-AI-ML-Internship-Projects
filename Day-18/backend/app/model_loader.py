from functools import lru_cache

from ultralytics import YOLO

from app.config import MODEL_PATH


@lru_cache(maxsize=1)
def load_model():
    """Load and cache the trained YOLO model."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"YOLO model not found at: {MODEL_PATH}"
        )

    model = YOLO(str(MODEL_PATH))

    print(f"YOLO model loaded successfully: {MODEL_PATH.name}")

    return model
