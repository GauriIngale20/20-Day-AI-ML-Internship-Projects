# Day 15 - Detection Evaluation and Thresholding

## 1. Project Objective
Evaluate the YOLOv8 fine-tuned model from Day-14, compare confidence thresholds, and analyze detection errors.

## 2. Model and Dataset
- Model: YOLOv8n fine-tuned model from Day-14
- Dataset: COCO8 from Day-11
- Validation images: 4
- Ground-truth objects: 17
- Image size: 640
- Device: CPU
- No additional model training performed.

## 3. Baseline Evaluation Results

| Metric | Result |
|---|---:|
| Precision | 85.79% |
| Recall | 89.52% |
| mAP50 | 93.72% |
| mAP50-95 | 64.66% |

## 4. Confidence Threshold Comparison

IoU threshold: 0.50

| Confidence | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| 0.10 | 11 | 11 | 6 | 0.500 | 0.647 | 0.564 |
| 0.25 | 11 | 3 | 6 | 0.786 | 0.647 | 0.710 |
| 0.50 | 4 | 1 | 13 | 0.800 | 0.235 | 0.364 |
| 0.75 | 3 | 0 | 14 | 1.000 | 0.176 | 0.300 |

The 0.25 confidence threshold achieved the highest F1 score in this experiment.

Higher confidence thresholds reduced false positives but also reduced recall.

## 5. Error Analysis

- Validation images checked: 4
- Images containing errors: 3
- False positives: 3
- False negatives: 6
- Total error instances: 9

**Total errors = 3 False Positives + 6 False Negatives.**

Annotated error images are saved

