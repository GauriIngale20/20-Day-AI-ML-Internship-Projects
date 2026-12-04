# Technical Review – VisionAI Object Detection Studio

## 1. Project Overview

VisionAI Object Detection Studio is a web-based computer vision application that detects objects in uploaded images using a fine-tuned YOLOv8n model.

The system combines a React frontend, FastAPI backend, and ONNX Runtime inference engine.

## 2. System Architecture

The application consists of four main components:

### Frontend

- Developed using React.js and Vite.
- Provides image upload functionality.
- Displays detection results and annotated images.
- Communicates with the backend API.

### Backend

- Developed using FastAPI.
- Validates uploaded images.
- Preprocesses image data.
- Handles prediction requests.
- Returns structured JSON responses.

### Object Detection Model

- Fine-tuned YOLOv8n model.
- Exported to ONNX format.
- Uses ONNX Runtime for CPU inference.
- Supports 80 COCO object classes.

### Deployment

- Frontend hosted on Vercel.
- Backend hosted on Render.
- Model stored in ONNX format on the backend.

## 3. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Backend information |
| GET | `/health` | Health and model status |
| POST | `/predict` | Image object detection |

The prediction endpoint accepts an uploaded image and returns detection information, including object labels, confidence scores, bounding boxes, and an annotated image.

## 4. Important Technical Decisions

### YOLOv8n Model

YOLOv8n was selected as a lightweight object detection model suitable for this application.

### ONNX Model Export

The original PyTorch backend exceeded the memory limit of the Render Free environment.

The model was exported to ONNX format to support a more deployment-friendly inference setup.

### CPU-Based Inference

ONNX Runtime performs inference using the CPU, avoiding a dependency on GPU hardware in the deployed environment.

### Frontend and Backend Separation

The frontend and backend are deployed separately. This makes the application easier to maintain and allows each component to be updated independently.

## 5. Technical Trade-off

The main trade-off was between using the original PyTorch model and using ONNX Runtime.

| PyTorch | ONNX Runtime |
|---|---|
| Original model format | Exported model format |
| Exceeded Render Free memory limit in this project | Used for deployment |
| Direct PyTorch integration | Requires ONNX export and integration |

ONNX Runtime was selected to address the deployment memory constraint.

## 6. Testing and Validation

| Validation | Result |
|---|---|
| Day-18 backend tests | 5 passed |
| Day-19 documentation tests | 15 passed |
| Frontend production build | Successful |
| Backend health check | Healthy |
| Model loading | Successful |
| Live object detection | Successfully demonstrated |

These results represent separate validation activities and should not be interpreted as a complete evaluation of model accuracy.

## 7. Error Handling and Potential Failure Cases

Possible failure situations include:

- Unsupported image formats.
- Empty or invalid image uploads.
- Images exceeding the upload size limit.
- Corrupted image files.
- Small or partially hidden objects.
- Poor lighting and blurred images.
- Objects outside the supported classes.

The application includes image validation and API error handling. Model predictions can still contain false positives or false negatives.

## 8. Deployment Considerations

The application uses:

**Frontend:** Vercel  
https://visionai-object-detection-studio.vercel.app/

**Backend:** Render  
https://visionai-77c9.onrender.com

**API Documentation:**  
https://visionai-77c9.onrender.com/docs

The Render Free instance may spin down after inactivity. As a result, the first request after a period of inactivity may take longer.

## 9. Current Limitations

- Supports a fixed set of 80 COCO classes.
- Detection quality depends on image quality and object visibility.
- Small and occluded objects may be missed.
- Inference performance depends on the available hardware.
- Comprehensive fairness and bias evaluation has not been completed.
- Testing the application does not prove that every model prediction is correct.

## 10. Future Technical Improvements

1. Evaluate the model on a larger and more diverse dataset.
2. Measure precision, recall, and mAP using ground-truth annotations.
3. Improve small-object detection.
4. Add batch image processing.
5. Add video object detection.
6. Improve inference speed and memory efficiency.
7. Add detection history and analytics.
8. Conduct more comprehensive robustness and bias evaluations.

## 11. Conclusion

The project demonstrates the integration of a computer vision model with a web application, API, and cloud deployment.

The technical review highlights the importance of model selection, deployment constraints, API validation, testing, and performance analysis.

The system has been successfully demonstrated, while further model evaluation and optimization remain important next steps.

