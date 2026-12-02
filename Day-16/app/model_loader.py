from pathlib import Path
from ultralytics import YOLO


# Repository root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Day-14 trained model
MODEL_PATH = (
    PROJECT_ROOT
    / "Day-14"
    / "runs"
    / "day14_yolov8n_finetune"
    / "weights"
    / "best.pt"
)


def load_model() -> YOLO:
    """Load the trained YOLO model."""
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Trained model not found: {MODEL_PATH}"
        )

    return YOLO(str(MODEL_PATH))
