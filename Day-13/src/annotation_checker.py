from pathlib import Path
import pandas as pd

from src.config import load_dataset_config


def check_annotation_file(label_path, split_name, num_classes):
    """Check YOLO annotation format and values."""
    issues = []

    if not label_path.exists():
        return [{
            "split": split_name,
            "label": label_path.name,
            "issue": "Missing label file"
        }]

    lines = label_path.read_text(encoding="utf-8").splitlines()

    if not lines:
        return [{
            "split": split_name,
            "label": label_path.name,
            "issue": "Empty annotation file"
        }]

    for line_number, line in enumerate(lines, start=1):
        values = line.split()

        if len(values) != 5:
            issues.append({
                "split": split_name,
                "label": label_path.name,
                "issue": f"Line {line_number}: Expected 5 values"
            })
            continue

        try:
            class_id = int(values[0])
            x_center, y_center, width, height = map(float, values[1:])
        except ValueError:
            issues.append({
                "split": split_name,
                "label": label_path.name,
                "issue": f"Line {line_number}: Non-numeric values"
            })
            continue

        if not 0 <= class_id < num_classes:
            issues.append({
                "split": split_name,
                "label": label_path.name,
                "issue": f"Line {line_number}: Invalid class ID {class_id}"
            })

        if not all(0 <= value <= 1 for value in
                   [x_center, y_center, width, height]):
            issues.append({
                "split": split_name,
                "label": label_path.name,
                "issue": f"Line {line_number}: Coordinates outside 0-1"
            })

        if width <= 0 or height <= 0:
            issues.append({
                "split": split_name,
                "label": label_path.name,
                "issue": f"Line {line_number}: Invalid box dimensions"
            })

    return issues


def validate_annotations():
    config = load_dataset_config()
    all_issues = []

    label_folders = [
        ("train", config["train_labels"]),
        ("val", config["val_labels"])
    ]

    for split_name, label_dir in label_folders:
        for label_path in sorted(label_dir.glob("*.txt")):
            all_issues.extend(
                check_annotation_file(
                    label_path,
                    split_name,
                    config["num_classes"]
                )
            )

    return pd.DataFrame(
        all_issues,
        columns=["split", "label", "issue"]
    )


if __name__ == "__main__":
    report = validate_annotations()

    if report.empty:
        print("All annotation files passed validation!")
        print("No annotation issues found.")
    else:
        print("\nAnnotation Issues:")
        print(report.to_string(index=False))

    print("\nTotal annotation issues:", len(report))
