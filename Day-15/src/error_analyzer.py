import csv
from pathlib import Path
from ultralytics import YOLO
from .evaluator import load_config, project_root, resolve_path
from .threshold_analyzer import (
    get_validation_paths,
    read_ground_truth,
    calculate_iou
)


def analyze_errors():
    config = load_config()
    model = YOLO(str(resolve_path(config["model"])))
    data_yaml = resolve_path(config["data"])

    image_dir, dataset_root, data = get_validation_paths(data_yaml)
    label_dir = dataset_root / "labels" / "val"

    error_dir = project_root() / config["runs_dir"] / "error_examples"
    error_dir.mkdir(parents=True, exist_ok=True)

    image_extensions = {".jpg", ".jpeg", ".png", ".bmp"}
    images = sorted(
        path for path in image_dir.iterdir()
        if path.suffix.lower() in image_extensions
    )

    rows = []
    error_count = 0
    threshold = 0.25

    for image_path in images:
        result = model.predict(
            source=str(image_path),
            conf=threshold,
            iou=config["iou_threshold"],
            imgsz=config["image_size"],
            device=config["device"],
            verbose=False
        )[0]

        height, width = result.orig_shape
        ground_truth = read_ground_truth(
            label_dir / f"{image_path.stem}.txt", width, height
        )

        predictions = []
        if result.boxes is not None:
            for box in result.boxes:
                predictions.append({
                    "class_id": int(box.cls.item()),
                    "box": box.xyxy[0].cpu().tolist()
                })

        matched_gt = set()
        false_positives = 0

        for pred in predictions:
            best_iou = 0.0
            best_index = None

            for index, gt in enumerate(ground_truth):
                if index in matched_gt:
                    continue
                if pred["class_id"] != gt["class_id"]:
                    continue

                iou = calculate_iou(pred["box"], gt["box"])
                if iou > best_iou:
                    best_iou = iou
                    best_index = index

            if best_index is not None and best_iou >= config["iou_threshold"]:
                matched_gt.add(best_index)
            else:
                false_positives += 1

        false_negatives = len(ground_truth) - len(matched_gt)

        if false_positives or false_negatives:
            error_count += false_positives + false_negatives

            saved_path = error_dir / f"{image_path.stem}_errors.jpg"
            result.save(filename=str(saved_path))

            rows.append({
                "image": image_path.name,
                "false_positives": false_positives,
                "false_negatives": false_negatives,
                "total_errors": false_positives + false_negatives,
                "annotated_image": str(saved_path.relative_to(project_root()))
            })

    report_dir = project_root() / config["output_dir"]
    report_dir.mkdir(parents=True, exist_ok=True)
    report_file = report_dir / "error_analysis.csv"

    with open(report_file, "w", newline="", encoding="utf-8") as file:
        fields = [
            "image", "false_positives", "false_negatives",
            "total_errors", "annotated_image"
        ]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nValidation images checked: {len(images)}")
    print(f"Images containing errors: {len(rows)}")
    print(f"Total FP + FN error instances: {error_count}")
    print(f"Error report saved: {report_file}")
    print(f"Annotated examples saved: {error_dir}")

    if error_count < 10:
        print("Note: Fewer than 10 errors were found in this small validation dataset.")
