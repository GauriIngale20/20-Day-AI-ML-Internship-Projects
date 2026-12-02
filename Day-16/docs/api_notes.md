# Day 16 - FastAPI Inference API

## Overview
This project serves a fine-tuned YOLOv8 object detection model through a FastAPI REST API.

## Model
- Model: YOLOv8n
- Source: Day-14 fine-tuned model
- Model file: `Day-14/runs/day14_yolov8n_finetune/weights/best.pt`

## Available Endpoints

### 1. Health Check
- Method: GET
- Endpoint: `/health`
- Purpose: Check API status and model loading status.

### 2. Object Detection
- Method: POST
- Endpoint: `/predict`
- Input: Image file using `multipart/form-data`
- Supported formats: JPEG, PNG, WEBP
- Maximum file size: 10 MB
- Output: JSON containing detected objects, confidence scores and bounding boxes.

## Response Fields

| Field | Description |
|---|---|
| filename | Uploaded image name |
| image_width | Image width in pixels |
| image_height | Image height in pixels |
| inference_time_ms | Inference time in milliseconds |
| total_detections | Number of detected objects |
| detections | List of detected objects |
| class_id | Numeric class identifier |
| class_name | Detected object name |
| confidence | Detection confidence |
| bbox | Bounding box coordinates |

## Run the API

From the repository root:

```powershell
python -m uvicorn app.main:app --app-dir .\Day-16 --host 127.0.0.1 --port 8000
```

## API Documentation
Open in browser:

`http://127.0.0.1:8000/docs`

## Error Handling
- 400: Empty or invalid image
- 413: File exceeds 10 MB
- 415: Unsupported file format
- 500: Inference failure
