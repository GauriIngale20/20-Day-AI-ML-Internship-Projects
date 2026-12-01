
# Day 14: YOLO Fine-Tuning

## Overview
This project demonstrates fine-tuning a pretrained YOLOv8n object detection model using the Ultralytics framework.

## Objectives
- Understand transfer learning.
- Configure YOLO training parameters.
- Fine-tune a pretrained detection model.
- Track experiment settings and training outputs.
- Save the best model checkpoint.

## Dataset
- Name: COCO8
- Training images: 4
- Validation images: 4
- Classes: 80
- Source: Day-11 dataset

## Pretrained Model
YOLOv8n pretrained weights from Day-12.

## Training Configuration

| Parameter | Value |
|---|---|
| Epochs | 3 |
| Image Size | 640 |
| Batch Size | 2 |
| Device | CPU |

## Project Structure
- `config/` - Training configuration
- `src/` - Training and utility modules
- `tests/` - Configuration and validation tests
- `docs/` - Training notes
- `runs/` - Training outputs and checkpoints
- `models/` - Model storage

## Installation

```bash
pip install -r requirements.txt
```

## Run Tests

From the repository root:

```bash
python -m pytest Day-14/tests -v
```

## Start Training

Run only after mentor approval:

```bash
python Day-14/main.py
```

## Expected Outputs
- Experiment configuration JSON
- Training logs
- `best.pt` checkpoint
- `last.pt` checkpoint
- Training plots

## Important Note
COCO8 contains only 8 images. This is a small learning experiment to understand the fine-tuning workflow, not a reliable measure of model generalization.

## Actual Training Results

Initial small-scale fine-tuning experiment completed successfully.

| Metric | Result |
|---|---:|
| Precision | 66.31% |
| Recall | 83.33% |
| mAP50 | 90.27% |
| mAP50-95 | 65.15% |

- Completed epochs: 3
- Best checkpoint: `runs/day14_yolov8n_finetune/weights/best.pt`
- Last checkpoint: `runs/day14_yolov8n_finetune/weights/last.pt`

Note: Metrics are from a very small COCO8 validation dataset and should not be treated as evidence of generalization. Further large-scale training requires mentor approval.
