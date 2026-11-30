from pathlib import Path
import yaml


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "config" / "dataset.yaml"


def load_dataset_config():
    """Load and validate the YOLO dataset configuration."""

    if not CONFIG_PATH.exists():
        raise FileNotFoundError(
            f"Dataset configuration not found: {CONFIG_PATH}"
        )

    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError("Invalid dataset YAML configuration.")

    dataset_root = Path(config["path"])

    if not dataset_root.is_absolute():
        dataset_root = (CONFIG_PATH.parent / dataset_root).resolve()

    names = config.get("names", {})

    return {
        "dataset_root": dataset_root,
        "train_images": dataset_root / config["train"],
        "val_images": dataset_root / config["val"],
        "train_labels": dataset_root / "labels" / "train",
        "val_labels": dataset_root / "labels" / "val",
        "names": names,
        "num_classes": len(names),
    }


if __name__ == "__main__":
    settings = load_dataset_config()

    print("Dataset configuration loaded successfully!")
    print("Dataset root:", settings["dataset_root"])
    print("Training images:", settings["train_images"])
    print("Validation images:", settings["val_images"])
    print("Number of classes:", settings["num_classes"])
