# Day 13 - Dataset Quality and Annotation QA

## Overview
This project validates a YOLO object detection dataset and checks its image-label structure, annotation quality, and data leakage between training and validation splits.

## Dataset
- Dataset: COCO8
- Source: Day-11 COCO8 dataset
- Training images: 4
- Validation images: 4
- Total images: 8
- Number of classes: 80

## Project Structure

```text
Day-13/
├── config/
│   └── dataset.yaml
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── dataset_validator.py
│   ├── annotation_checker.py
│   ├── leakage_checker.py
│   └── report_generator.py
├── tests/
│   ├── __init__.py
│   └── test_validator.py
├── reports/
│   ├── dataset_validation.csv
│   └── annotation_issues.csv
├── docs/
│   └── qa_checklist.md
├── main.py
├── requirements.txt
└── README.md
```

## Features
- Validates dataset directories.
- Checks matching image and label files.
- Validates YOLO annotation format.
- Checks class IDs and bounding box coordinates.
- Detects duplicate image names across splits.
- Generates CSV validation reports.
- Includes automated pytest tests.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run image-label validation:

```bash
python -m src.dataset_validator
```

Run annotation validation:

```bash
python -m src.annotation_checker
```

Run leakage check:

```bash
python -m src.leakage_checker
```

Generate reports:

```bash
python -m src.report_generator
```

Run automated tests:

```bash
python -m pytest tests/ -v
```

## Results

- Total image-label records: 8
- Missing images: 0
- Missing labels: 0
- Annotation issues: 0
- Image leakage duplicates: 0
- Automated tests: 3 passed

## Conclusion

The COCO8 dataset passed all implemented image-label, annotation, and image-name leakage checks. The validation reports and QA checklist were generated successfully.
