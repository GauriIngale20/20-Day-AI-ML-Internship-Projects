from pathlib import Path
import csv
import yaml
from ultralytics import YOLO


def project_root():
    return Path(__file__).resolve().parents[1]


def load_config():
    config_path = project_root() / "config" / "evaluation_config.yaml"
    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def resolve_path(value):
    return (project_root() / value).resolve()


def run_baseline_evaluation():
    config = load_config()
    model_path = resolve_path(config["model"])
    data_path = resolve_path(config["data"])

    if not model_path.exists():
        raise FileNotFoundError(f"Model not found: {model_path}")
    if not data_path.exists():
        raise FileNotFoundError(f"Dataset YAML not found: {data_path}")

    model = YOLO(str(model_path))

    runs_dir = project_root() / config["runs_dir"]
    runs_dir.mkdir(parents=True, exist_ok=True)

    metrics = model.val(
        data=str(data_path),
        split="val",
        imgsz=config["image_size"],
        batch=config["batch_size"],
        device=config["device"],
        plots=True,
        project=str(runs_dir),
        name="baseline_evaluation",
        exist_ok=True,
        verbose=False
    )

    report_dir = project_root() / config["output_dir"]
    report_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "precision": float(metrics.box.mp),
        "recall": float(metrics.box.mr),
        "mAP50": float(metrics.box.map50),
        "mAP50_95": float(metrics.box.map),
    }

    output_file = report_dir / "baseline_metrics.csv"
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["metric", "value"])
        for name, value in summary.items():
            writer.writerow([name, value])

    print("\nBaseline Evaluation Results")
    for name, value in summary.items():
        print(f"{name}: {value:.4f}")

    print(f"\nReport saved: {output_file}")
    print(f"Plots saved under: {runs_dir / 'baseline_evaluation'}")

    return summary
