from pathlib import Path


def validate_model(model_path):
    """Check whether pretrained YOLO model exists."""

    path = Path(model_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Pretrained model not found: {path}"
        )

    if path.suffix.lower() != ".pt":
        raise ValueError("Model file must have .pt extension.")

    return True


def validate_dataset(data_path):
    """Check whether dataset YAML file exists."""

    path = Path(data_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset YAML not found: {path}"
        )

    if path.suffix.lower() not in [".yaml", ".yml"]:
        raise ValueError("Dataset configuration must be YAML.")

    return True
