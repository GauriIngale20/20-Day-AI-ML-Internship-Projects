# Day-14: YOLO Fine-Tuning Training Results

## Experiment Details
- Model: YOLOv8n
- Pretrained weights: Day-12/models/yolov8n.pt
- Dataset: COCO8
- Training images: 4
- Validation images: 4
- Epochs completed: 3
- Image size: 640
- Batch size: 2
- Device: CPU

## Final Training Metrics

| Metric | Result |
|---|---:|
| Precision | 0.66312 |
| Recall | 0.83333 |
| mAP@50 | 0.90269 |
| mAP@50-95 | 0.65148 |

## Generated Outputs
- weights/best.pt
- weights/last.pt
- results.csv
- results.png
- confusion_matrix.png
- BoxF1_curve.png
- BoxPR_curve.png
- BoxP_curve.png
- BoxR_curve.png

## Observation
The YOLOv8n model completed all 3 training epochs successfully.
The experiment demonstrates the basic fine-tuning workflow using pretrained weights.

Note: COCO8 contains only 4 training and 4 validation images in this experiment. Therefore, these metrics are for learning and experimentation only and should not be treated as real-world performance benchmarks.
