from pathlib import Path
import pandas as pd

from src.config import load_dataset_config

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp"}


def validate_split(image_dir, label_dir, split_name):
    """Validate image-label pairs for one dataset split."""
    results = []

    if not image_dir.exists():
        raise FileNotFoundError(f"Image directory not found: {image_dir}")

    if not label_dir.exists():
        raise FileNotFoundError(f"Label directory not found: {label_dir}")

    images = sorted(
        file for file in image_dir.iterdir()
        if file.is_file() and file.suffix.lower() in IMAGE_EXTENSIONS
    )

    labels = sorted(label_dir.glob("*.txt"))
    label_names = {file.stem for file in labels}

    for image_path in images:
        label_path = label_dir / f"{image_path.stem}.txt"

        results.append({
            "split": split_name,
            "image": image_path.name,
            "label": label_path.name if label_path.exists() else "",
            "image_exists": True,
            "label_exists": label_path.exists(),
            "status": "OK" if label_path.exists() else "Missing label"
        })

    for label_path in labels:
        if label_path.stem not in {image.stem for image in images}:
            results.append({
                "split": split_name,
                "image": "",
                "label": label_path.name,
                "image_exists": False,
                "label_exists": True,
                "status": "Missing image"
            })

    return results


def validate_dataset():
    config = load_dataset_config()

    results = []
    results.extend(
        validate_split(
            config["train_images"],
            config["train_labels"],
            "train"
        )
    )
    results.extend(
        validate_split(
            config["val_images"],
            config["val_labels"],
            "val"
        )
    )

    return pd.DataFrame(results)


if __name__ == "__main__":
    report = validate_dataset()

    print("\nDataset Image-Label Validation")
    print(report.to_string(index=False))

    print("\nTotal records:", len(report))
    print("Missing labels:", (report["status"] == "Missing label").sum())
    print("Missing images:", (report["status"] == "Missing image").sum())
