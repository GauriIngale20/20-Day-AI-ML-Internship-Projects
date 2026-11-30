from pathlib import Path

from src.dataset_validator import validate_dataset
from src.annotation_checker import validate_annotations
from src.leakage_checker import check_image_leakage

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_ROOT / "reports"


def generate_reports():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    # Image-label validation report
    dataset_report = validate_dataset()
    dataset_report.to_csv(
        REPORT_DIR / "dataset_validation.csv",
        index=False
    )

    # Annotation quality report
    annotation_report = validate_annotations()
    annotation_report.to_csv(
        REPORT_DIR / "annotation_issues.csv",
        index=False
    )

    # Leakage check
    duplicates = check_image_leakage()

    # Summary
    print("\nReports generated successfully!")
    print("Dataset validation records:", len(dataset_report))
    print("Annotation issues:", len(annotation_report))
    print("Image leakage duplicates:", len(duplicates))
    print("Report folder:", REPORT_DIR)


if __name__ == "__main__":
    generate_reports()
