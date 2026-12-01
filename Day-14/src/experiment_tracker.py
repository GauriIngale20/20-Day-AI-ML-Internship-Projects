import json
from pathlib import Path
from datetime import datetime


def save_experiment(config, output_dir):
    """Save training experiment settings as JSON."""

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    experiment_info = {
        "experiment_name": config.get("name"),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "model": config.get("model"),
        "dataset": config.get("data"),
        "epochs": config.get("epochs"),
        "image_size": config.get("imgsz"),
        "batch_size": config.get("batch"),
        "device": config.get("device"),
    }

    report_path = output_dir / "experiment_config.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(experiment_info, file, indent=4)

    return report_path
