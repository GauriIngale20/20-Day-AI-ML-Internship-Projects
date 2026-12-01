from pathlib import Path
import yaml
from ultralytics import YOLO

from src.config import load_config
from src.model_utils import validate_model, validate_dataset
from src.experiment_tracker import save_experiment


def train_model():
    """Run a controlled YOLO fine-tuning experiment."""

    config = load_config()

    # Validate pretrained model and dataset
    validate_model(config["model"])
    validate_dataset(config["data"])

    project_root = Path(__file__).resolve().parent.parent
    output_dir = project_root / config["project"]

    # Load original COCO8 YAML
    with open(config["data"], "r", encoding="utf-8") as file:
        dataset_config = yaml.safe_load(file)

    # Set the actual COCO8 dataset directory
    dataset_config["path"] = str(
        Path(config["data"]).parent.resolve()
    )

    # Create a corrected Day-14 dataset configuration
    resolved_yaml = project_root / "config" / "coco8_resolved.yaml"

    with open(resolved_yaml, "w", encoding="utf-8") as file:
        yaml.safe_dump(dataset_config, file, sort_keys=False)

    config["data"] = str(resolved_yaml)

    # Save experiment settings
    report_path = save_experiment(config, output_dir)

    print("\nStarting YOLO fine-tuning experiment...")
    print(f"Model: {config['model']}")
    print(f"Dataset: {config['data']}")
    print(f"Dataset root: {dataset_config['path']}")
    print(f"Epochs: {config['epochs']}")
    print(f"Image size: {config['imgsz']}")
    print(f"Batch size: {config['batch']}")
    print(f"Device: {config['device']}")
    print(f"Experiment settings: {report_path}")

    # Load pretrained model
    model = YOLO(config["model"])

    # Start training
    results = model.train(
        data=config["data"],
        epochs=config["epochs"],
        imgsz=config["imgsz"],
        batch=config["batch"],
        device=config["device"],
        workers=config["workers"],
        project=str(output_dir),
        name=config["name"],
        exist_ok=config["exist_ok"],
        pretrained=config["pretrained"],
        save=config["save"],
        plots=config["plots"],
        verbose=config["verbose"],
    )

    print("\nTraining completed successfully!")
    print(f"Training results: {results}")

    return results

