# Final Demo Report – VisionAI Object Detection Studio

## 1. Project Overview

VisionAI Object Detection Studio is an AI-powered web application that detects objects in uploaded images using a fine-tuned YOLOv8n object detection model.

The application provides an interactive frontend and a FastAPI backend. The model is exported to ONNX format and executed using ONNX Runtime on CPU.

## 2. Project Objectives

- Build an image-based object detection application.
- Integrate a trained YOLOv8n model with a backend API.
- Develop a user-friendly React frontend.
- Display object labels, confidence scores, and bounding boxes.
- Deploy the frontend and backend.
- Test application functionality and document limitations.

## 3. Live Demonstration

**Frontend:** https://visionai-object-detection-studio.vercel.app/

**Backend:** https://visionai-77c9.onrender.com

**API Documentation:** https://visionai-77c9.onrender.com/docs

### Demonstration Steps

1. Open the deployed web application.
2. Upload a supported image.
3. Submit the image for detection.
4. Wait for the backend to process the image.
5. Review the detected objects and confidence scores.
6. Check the bounding boxes and annotated image.
7. Download the annotated result.

## 4. System Architecture

The application follows a frontend-backend architecture.

- **Frontend:** React.js and Vite provide the user interface.
- **Backend:** FastAPI handles image uploads and prediction requests.
- **Model:** Fine-tuned YOLOv8n exported to ONNX format.
- **Inference Engine:** ONNX Runtime performs CPU-based inference.
- **Deployment:** Vercel hosts the frontend and Render hosts the backend.

### Application Workflow

1. User uploads an image.
2. Frontend sends the image to the `/predict` API.
3. Backend validates and preprocesses the image.
4. ONNX Runtime performs object detection.
5. Backend returns detection results and an annotated image.
6. Frontend displays the results.

## 5. Dataset Quality and Model Evaluation

### Day-11 Dataset Quality Analysis

| Metric | Result |
|---|---:|
| Total images | 8 |
| Training images | 4 |
| Validation images | 4 |
| Total annotated objects | 30 |
| Valid annotation images | 8 |
| Invalid annotation images | 0 |
| Missing annotation images | 0 |

The COCO8 dataset was used to inspect image and annotation quality.

### Day-12 Sample Inference

| Metric | Result |
|---|---:|
| Sample images | 2 |
| Total detections | 9 |
| Unique detected classes | 4 |

These results represent sample inference using the pretrained YOLOv8 Nano model, not a full evaluation of the final fine-tuned model.

## 6. Performance Observations

The following measurements were recorded during Day-17 benchmarking:

| Metric | Result |
|---|---:|
| Model size | Approximately 6.54 MB |
| Model loading time | 99.69 ms |
| First image inference | 5477.61 ms |
| Average inference time (4 images) | 1465.35 ms |
| Average inference time (last 3 images) | 127.93 ms |
| Memory after inference | 387.07 MB |

The first inference was considerably slower than subsequent inferences, indicating warm-up or initial processing overhead.

A separate live API example returned 4 detected objects with an inference time of 287.19 ms. This is one sample request, not a guaranteed performance figure.

The Day-17 mocked API benchmark reported an average latency of 6.50 ms. This measured mocked API behavior and must not be interpreted as actual model inference time.

## 7. Testing and Validation

| Component | Validation Result |
|---|---|
| Day-18 Backend tests | 5 passed |
| Day-19 Documentation tests | 15 passed |
| Frontend production build | Successful |
| Backend health endpoint | Healthy |
| Model loading on deployment | Successful |
| Live image detection | Successfully demonstrated |

The Day-18 and Day-19 test results represent separate test suites.

## 8. Technical Trade-off

The original PyTorch-based backend exceeded the memory limit of the Render Free environment.

To address this deployment constraint, the model was exported to ONNX and integrated with ONNX Runtime for CPU-based inference.

This reduced deployment resource requirements but introduced an additional model-export and inference-integration step.

## 9. Potential Failure Scenario

A small, blurred, or partially hidden object may not be detected correctly.

This is a potential limitation of the object detection system, not a claim that a specific failed detection was observed during testing.

Possible reasons include:
- Low image resolution.
- Poor lighting.
- Object occlusion.
- Complex backgrounds.
- Objects outside the supported classes.

## 10. Future Improvements

- Test on a larger and more diverse dataset.
- Evaluate precision, recall, and mAP using ground-truth annotations.
- Improve detection of small and partially hidden objects.
- Add batch image processing.
- Add video object detection.
- Improve inference speed and memory usage.
- Add detection history and analytics.

## 11. Conclusion

VisionAI Object Detection Studio demonstrates the integration of computer vision, model deployment, API development, frontend development, and software testing.

The final demonstration provides an opportunity to explain the complete workflow, discuss technical decisions, understand system limitations, and identify future improvements.

The application has been successfully deployed and demonstrated, but further evaluation and improvement are required before considering it production-ready.