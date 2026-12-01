# Day 15 – Detection Evaluation Notes

## 1. Objective
The objective of Day-15 was to evaluate the YOLOv8 fine-tuned model from Day-14, compare different confidence thresholds, and inspect detection errors.

## 2. Evaluation Setup
- Model: YOLOv8n fine-tuned model
- Dataset: COCO8 validation dataset
- Validation images: 4
- Ground-truth objects: 17
- Image size: 640
- Device: CPU
- IoU threshold for custom analysis: 0.50
- Confidence thresholds: 0.10, 0.25, 0.50, 0.75

No additional model training was performed.

## 3. Baseline Evaluation Results

| Metric | Result |
|---|---:|
| Precision | 85.79% |
| Recall | 89.52% |
| mAP50 | 93.72% |
| mAP50-95 | 64.66% |

## 4. Confidence Threshold Analysis

| Threshold | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| 0.10 | 11 | 11 | 6 | 0.500 | 0.647 | 0.564 |
| 0.25 | 11 | 3 | 6 | 0.786 | 0.647 | 0.710 |
| 0.50 | 4 | 1 | 13 | 0.800 | 0.235 | 0.364 |
| 0.75 | 3 | 0 | 14 | 1.000 | 0.176 | 0.300 |

### Observations
- At 0.10 confidence, more detections were produced, but false positives increased.
- At 0.25 confidence, the highest F1 score of 0.710 was achieved.
- At 0.50 confidence, precision remained high, but recall decreased.
- At 0.75 confidence, no false positives were recorded, but many actual objects were missed.

For this small experiment, 0.25 gave the best balance between precision and recall.

## 5. Error Analysis

- Validation images checked: 4
- Images containing errors: 3
- False positives: 3
- False negatives: 6
- Total error instances: 9

Error examples were found in:
- 000000000042.jpg
- 000000000049.jpg
- 000000000061.jpg

Annotated images are available in `runs/error_examples/`.

The target was at least 10 useful error examples. Only 9 actual error instances were identified, so no artificial examples were added.

## 6. Generated Reports
- `baseline_metrics.csv`
- `threshold_comparison.csv`
- `class_wise_results.csv`
- `error_analysis.csv`

## 7. Visualizations
The baseline evaluation generated:
- Confusion matrix
- Normalized confusion matrix
- Precision curve
- Recall curve
- F1 curve
- Precision-Recall curve
- Validation label and prediction images

## 8. Limitations
The COCO8 validation dataset contains only four images. Therefore, these results are useful for educational evaluation and threshold comparison but are not sufficient to establish general model performance.

Baseline Ultralytics metrics and custom fixed-threshold metrics use different evaluation calculations and should not be directly compared.

## 9. Conclusion
Day-15 successfully evaluated the Day-14 YOLOv8 model, compared four confidence thresholds, generated class-wise reports, and identified actual false-positive and false-negative detection cases.