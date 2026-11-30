from src.report_generator import generate_reports
from src.annotation_checker import validate_annotations
from src.dataset_validator import validate_dataset
from src.leakage_checker import check_image_leakage


def main():
    print("=" * 50)
    print("DAY 13 - DATASET QUALITY AND ANNOTATION QA")
    print("=" * 50)

    print("\n1. IMAGE-LABEL VALIDATION")
    dataset_report = validate_dataset()
    print(dataset_report.to_string(index=False))

    print("\n2. ANNOTATION QUALITY")
    annotation_report = validate_annotations()
    print("Annotation issues:", len(annotation_report))

    print("\n3. IMAGE LEAKAGE")
    duplicates = check_image_leakage()

    print("\n4. GENERATING REPORTS")
    generate_reports()

    print("\nDAY 13 TASK COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
