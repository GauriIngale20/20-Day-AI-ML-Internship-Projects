from pathlib import Path
import csv
import yaml
from ultralytics import YOLO
from .evaluator import load_config, project_root, resolve_path


def calculate_iou(box_a, box_b):
    x1 = max(box_a[0], box_b[0])
    y1 = max(box_a[1], box_b[1])
    x2 = min(box_a[2], box_b[2])
    y2 = min(box_a[3], box_b[3])

    intersection = max(0, x2 - x1) * max(0, y2 - y1)
    area_a = max(0, box_a[2] - box_a[0]) * max(0, box_a[3] - box_a[1])
    area_b = max(0, box_b[2] - box_b[0]) * max(0, box_b[3] - box_b[1])
    union = area_a + area_b - intersection

    return intersection / union if union > 0 else 0.0


def get_validation_paths(data_yaml):
    with open(data_yaml, "r", encoding="utf-8") as file:
        data = yaml.safe_load(file)

    dataset_root = Path(data.get("path", data_yaml.parent))
    if not dataset_root.is_absolute():
        dataset_root = (data_yaml.parent / dataset_root).resolve()

    val_images = Path(data["val"])
    if not val_images.is_absolute():
        val_images = dataset_root / val_images

    return val_images, dataset_root, data


def read_ground_truth(label_path, image_width, image_height):
    objects = []
    if not label_path.exists():
        return objects

    for line in label_path.read_text(encoding="utf-8").splitlines():
        values = line.split()
        if len(values) != 5:
            continue

        class_id = int(float(values[0]))
        x_center, y_center, width, height = map(float, values[1:])

        x1 = (x_center - width / 2) * image_width
        y1 = (y_center - height / 2) * image_height
        x2 = (x_center + width / 2) * image_width
        y2 = (y_center + height / 2) * image_height

        objects.append({
            "class_id": class_id,
            "box": [x1, y1, x2, y2]
        })

    return objects


def analyze_thresholds():
    config = load_config()
    model = YOLO(str(resolve_path(config["model"])))
    data_yaml = resolve_path(config["data"])

    image_dir, dataset_root, data = get_validation_paths(data_yaml)
    label_dir = dataset_root / "labels" / "val"

    image_extensions = {".jpg", ".jpeg", ".png", ".bmp"}
    images = sorted(
        path for path in image_dir.iterdir()
        if path.suffix.lower() in image_extensions
    )

    if not images:
        raise FileNotFoundError(f"No validation images found in {image_dir}")

    rows = []
    class_rows = []

    for threshold in config["confidence_thresholds"]:
        total_tp = total_fp = total_fn = 0
        class_counts = {}

        for image_path in images:
            prediction = model.predict(
                source=str(image_path),
                conf=float(threshold),
                iou=config["iou_threshold"],
                imgsz=config["image_size"],
                device=config["device"],
                verbose=False
            )[0]

            height, width = prediction.orig_shape
            label_path = label_dir / f"{image_path.stem}.txt"
            ground_truth = read_ground_truth(label_path, width, height)

            predicted = []
            if prediction.boxes is not None:
                for box in prediction.boxes:
                    predicted.append({
                        "class_id": int(box.cls.item()),
                        "box": box.xyxy[0].cpu().tolist()
                    })

            matched_gt = set()
            tp = fp = 0

            for pred in predicted:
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
                    tp += 1
                    class_id = pred["class_id"]
                    class_counts.setdefault(class_id, [0, 0, 0])
                    class_counts[class_id][0] += 1
                else:
                    fp += 1
                    class_id = pred["class_id"]
                    class_counts.setdefault(class_id, [0, 0, 0])
                    class_counts[class_id][1] += 1

            fn = len(ground_truth) - len(matched_gt)

            for index, gt in enumerate(ground_truth):
                if index not in matched_gt:
                    class_id = gt["class_id"]
                    class_counts.setdefault(class_id, [0, 0, 0])
                    class_counts[class_id][2] += 1

            total_tp += tp
            total_fp += fp
            total_fn += fn

        precision = total_tp / (total_tp + total_fp) if total_tp + total_fp else 0
        recall = total_tp / (total_tp + total_fn) if total_tp + total_fn else 0
        f1 = (
            2 * precision * recall / (precision + recall)
            if precision + recall else 0
        )

        rows.append({
            "confidence_threshold": threshold,
            "TP": total_tp,
            "FP": total_fp,
            "FN": total_fn,
            "precision": precision,
            "recall": recall,
            "F1": f1
        })

        for class_id, counts in sorted(class_counts.items()):
            tp, fp, fn = counts
            class_precision = tp / (tp + fp) if tp + fp else 0
            class_recall = tp / (tp + fn) if tp + fn else 0

            class_rows.append({
                "confidence_threshold": threshold,
                "class_id": class_id,
                "class_name": str(data.get("names", {}).get(class_id, class_id)),
                "TP": tp,
                "FP": fp,
                "FN": fn,
                "precision": class_precision,
                "recall": class_recall
            })

        print(
            f"Threshold {threshold:.2f}: "
            f"TP={total_tp}, FP={total_fp}, FN={total_fn}, "
            f"Precision={precision:.3f}, Recall={recall:.3f}, F1={f1:.3f}"
        )

    report_dir = project_root() / config["output_dir"]
    report_dir.mkdir(parents=True, exist_ok=True)

    for filename, records in [
        ("threshold_comparison.csv", rows),
        ("class_wise_results.csv", class_rows)
    ]:
        if records:
            with open(report_dir / filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=records[0].keys())
                writer.writeheader()
                writer.writerows(records)

    print(f"\nThreshold reports saved in: {report_dir}")
    return rows
