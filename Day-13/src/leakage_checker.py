from src.config import load_dataset_config


def check_image_leakage():
    """Find duplicate image names across train and validation splits."""
    config = load_dataset_config()

    train_images = {
        path.name
        for path in config["train_images"].iterdir()
        if path.is_file()
    }

    val_images = {
        path.name
        for path in config["val_images"].iterdir()
        if path.is_file()
    }

    duplicates = sorted(train_images.intersection(val_images))

    print("\nImage Leakage Check")
    print("Training images:", len(train_images))
    print("Validation images:", len(val_images))

    if duplicates:
        print("\nDuplicate images found:")
        for image in duplicates:
            print(image)
    else:
        print("\nNo image leakage detected!")

    return duplicates


if __name__ == "__main__":
    check_image_leakage()
