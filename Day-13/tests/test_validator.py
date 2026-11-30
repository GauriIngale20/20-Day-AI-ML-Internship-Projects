from src.dataset_validator import validate_dataset
from src.annotation_checker import validate_annotations
from src.leakage_checker import check_image_leakage


def test_dataset_validation():
    report = validate_dataset()

    assert len(report) == 8
    assert report["label_exists"].all()
    assert report["image_exists"].all()


def test_annotation_validation():
    report = validate_annotations()

    assert report.empty


def test_image_leakage():
    duplicates = check_image_leakage()

    assert duplicates == []
