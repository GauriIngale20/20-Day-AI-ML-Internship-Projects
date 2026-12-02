# Day 16 - Serve Inference with FastAPI

## Project Overview

This project serves a fine-tuned YOLOv8 object detection model locally through a FastAPI REST API. Users can upload an image through a REST API and receive object detection results in JSON format, including class names, confidence scores, and bounding boxes.

The API uses the fine-tuned YOLOv8n model developed in Day 14.

## Objectives

- Serve a trained YOLO model through a REST API.
- Accept image uploads using FastAPI.
- Validate uploaded image files.
- Return object detections in JSON format.
- Include confidence scores and bounding box coordinates.
- Provide interactive API documentation using Swagger UI.
- Test API endpoints and input validation.

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Ultralytics YOLOv8
- Pillow
- Pydantic
- Pytest
- HTTPX

## Project Structure

```text
Day-16/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── model_loader.py
│   ├── inference.py
│   └── schemas.py
├── docs/
│   └── api_notes.md
├── examples/
│   ├── sample_request.md
│   └── sample_response.json
├── outputs/
│   └── prediction_test.json
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   └── test_schemas.py
├── requirements.txt
└── README.md
```

## Model Information

- Model: YOLOv8n
- Source: Fine-tuned model from Day 14
- Model file: `Day-14/runs/day14_yolov8n_finetune/weights/best.pt`
- Purpose: Object detection on uploaded images.

The model is loaded once when the FastAPI application starts.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API and model availability |
| POST | `/predict` | Detect objects in an uploaded image |

### 1. Health Check

Endpoint:

`GET /health`

Checks whether the API is running and the detection model is loaded.

Example response:

```json
{
  "status": "ok",
  "model_loaded": true
}
```

### 2. Image Prediction

Endpoint:

`POST /predict`

Accepts an image through multipart/form-data and returns:

- Uploaded filename
- Image width and height
- Inference time
- Total detections
- Detected class names
- Confidence scores
- Bounding box coordinates

Supported image formats:

- JPEG
- PNG
- WEBP

Maximum upload size: 10 MB.

## Installation and Setup

Install dependencies from the repository root:

```powershell
python -m pip install -r .\Day-16\requirements.txt
```

## Run Locally

Start the API from the repository root:

```powershell
python -m uvicorn app.main:app --app-dir .\Day-16 --host 127.0.0.1 --port 8000
```

Open the interactive API documentation:

`http://127.0.0.1:8000/docs`

Use the `/predict` endpoint to upload an image and test object detection.

## Example Prediction

A validation image from the Day-11 COCO8 dataset was successfully processed through the `/predict` endpoint.

Actual API result:

- HTTP Status: 200 OK
- Image dimensions: 640 × 478
- Total detections: 2
- Detected classes: Suitcase and Dog

The actual prediction output is available in:

- `examples/sample_response.json`
- `outputs/prediction_test.json`

## Error Handling

The API includes input validation and handles the following cases:

| HTTP Status | Condition |
|---|---|
| 400 | Empty or invalid image |
| 413 | Uploaded file exceeds 10 MB |
| 415 | Unsupported file format |
| 500 | Inference failure |
| 503 | Detection model unavailable |

## Testing

Automated tests are implemented using Pytest.

Run tests from the repository root:

```powershell
python -m pytest .\Day-16\tests -v
```

### Test Results

- Total tests: 10
- Passed: 10
- Failed: 0

### API Integration Tests

- Health endpoint
- Valid image prediction
- Unsupported file type
- Invalid image content
- Empty file upload
- Maximum file size validation

### Schema Tests

- Bounding box validation
- Detection response validation
- Confidence score validation
- Prediction response validation

## Documentation and Examples

- `docs/api_notes.md` - API details and response information.
- `examples/sample_request.md` - Example API request.
- `examples/sample_response.json` - Example JSON response.
- `outputs/prediction_test.json` - Actual prediction output.

## Learning Outcomes

- FastAPI application development.
- REST API endpoint creation.
- YOLO model loading and inference.
- Image upload and validation.
- Pydantic response schema validation.
- JSON API responses.
- API integration testing using Pytest.
- Interactive API documentation using Swagger UI.

## Conclusion

Successfully integrated and served the fine-tuned YOLOv8n model locally using FastAPI. The API accepts image uploads, validates input files, performs object detection, and returns structured JSON predictions.
