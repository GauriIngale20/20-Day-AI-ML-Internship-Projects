# Day 14: YOLO Fine-Tuning

## Objective
Fine-tune a pretrained YOLOv8n object detection model using transfer learning.

## Dataset
- Dataset: COCO8
- Training images: 4
- Validation images: 4
- Classes: 80

## Pretrained Model
- Model: YOLOv8n
- Source: Day-12 pretrained weights

## Training Configuration
- Epochs: 3
- Image size: 640
- Batch size: 2
- Device: CPU

## Concepts Learned
1. Transfer learning
2. Pretrained YOLO weights
3. Epochs and batch size
4. Image size and device selection
5. Experiment tracking
6. Model checkpoints

## Expected Outputs
- Training logs
- Experiment configuration JSON
- Best model checkpoint (best.pt)
- Last model checkpoint (last.pt)

## Observation
COCO8 contains only 8 images. This experiment is intended
for learning and testing the YOLO fine-tuning workflow.
It is not sufficient to establish model generalization.

## Training Status
Pending mentor approval and execution.
