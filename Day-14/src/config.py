from pathlib import Path
import yaml


# Day-14 project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

CONFIG_PATH = PROJECT_ROOT / "config" / "train_config.yaml"


def load_config():
    """Load YOLO training configuration from YAML."""

    if not CONFIG_PATH.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {CONFIG_PATH}"
        )

    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError("Invalid training configuration.")

    required_keys = [
        "model",
        "data",
        "epochs",
        "imgsz",
        "batch",
        "device",
    ]

    for key in required_keys:
        if key not in config:
            raise ValueError(f"Missing configuration key: {key}")

    # Resolve relative paths from project root
    config["model"] = str(
        (PROJECT_ROOT / config["model"]).resolve()
    )

    config["data"] = str(
        (PROJECT_ROOT / config["data"]).resolve()
    )

    return config
