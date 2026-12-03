# Model Card – VisionAI Object Detection System

## 1. Model Overview

The VisionAI Object Detection System is an image-based object detection application developed during the 20-Day AI/ML Internship.

It uses YOLO-based object detection to identify objects in uploaded images and generate bounding boxes, class labels, and confidence scores.

The project evolved from pretrained YOLOv8n inference to a fine-tuned model, a FastAPI inference service, and a web-based application using ONNX Runtime.

## 2. Model Details

| Attribute | Description |
|---|---|
| Model Architecture | YOLOv8n |
| Model Type | Object Detection |
| Original Framework | Ultralytics YOLO |
| Fine-tuned Model | Day-14 best.pt |
| Deployment Format | ONNX |
| Deployment Runtime | ONNX Runtime |
| Deployment Model File | backend/models/best.onnx |
| Input Type | Image |
| Deployment Input Size | 320 × 320 |
| Confidence Threshold | 0.25 |
| Supported Classes | 80 COCO classes |

## 3. Model Development History

### Day 12 – Pretrained Model

- Used pretrained YOLOv8 Nano.
- Performed single-image and batch inference.
- Processed 2 sample images.
- Detected 9 objects across 4 unique classes.
- Generated annotated images, CSV reports, and visualizations.

### Day 14 – Fine-tuned Model

- Fine-tuned YOLOv8n using the project dataset.
- Saved the best model weights as `best.pt`.
- This model was subsequently used in the Day-16 and Day-17 applications.

### Day 16 – FastAPI Integration

- Integrated the fine-tuned YOLOv8n model with FastAPI.
- Created `/health` and `/predict` endpoints.
- Supported JPEG, PNG, and WEBP image uploads.
- Implemented image validation and structured JSON responses.
- Automated tests: 10 passed.

### Day 18 – ONNX Deployment

- Exported the object detection model to ONNX format.
- Integrated ONNX Runtime for CPU-based inference.
- Used `best.onnx` for deployment.
- Developed the VisionAI web application with React and FastAPI.

## 4. Intended Use

The system is intended for:

- Educational object detection demonstrations.
- Image-based object identification.
- Computer vision learning and experimentation.
- Testing object detection APIs.
- Demonstrating model deployment in a web application.

## 5. Input and Output

### Input

- Image formats: JPG, JPEG, PNG, WEBP.
- Maximum upload size: 10 MB.
- Deployment input dimensions: 320 × 320.

### Output

The application provides:

- Detected object names.
- Confidence scores.
- Bounding box coordinates.
- Total number of detections.
- Inference time.
- Annotated output image.

## 6. Performance Information

### Day 17 – Fine-tuned YOLOv8n Benchmark

| Metric | Measured Result |
|---|---:|
| Model size | Approximately 6.54 MB |
| Model loading time | 99.69 ms |
| Images benchmarked | 4 |
| Total detections | 14 |
| Average inference time (all 4 images) | 1465.35 ms |
| Average inference time (last 3 images) | 127.93 ms |
| Memory after inference | 387.07 MB |

The first inference was significantly slower than subsequent inferences, likely because of model warm-up and execution overhead.

The Day-17 mocked API latency was 6.50 ms on average. This is not actual model inference latency.

## 7. Limitations

- Detection accuracy depends on image quality and object visibility.
- Small, blurred, or partially hidden objects may not be detected correctly.
- The model supports a fixed set of 80 COCO classes in the Day-18 application.
- Predictions may contain false positives and false negatives.
- Performance depends on available hardware and execution environment.
- The system has not been validated for every real-world environment.

## 8. Ethical Considerations

- Use the system only for lawful and responsible purposes.
- Avoid uploading private or sensitive images without permission.
- Do not treat model predictions as guaranteed facts.
- Human verification is recommended for important decisions.
- Be aware of possible dataset bias and detection errors.

## 9. Deployment Information

Application Name: VisionAI – Object Detection Studio

Frontend: React.js and Vite

Backend: FastAPI

Inference Runtime: ONNX Runtime

Deployment Model: `best.onnx`

Frontend URL:
https://visionai-object-detection-studio-lqx0ovw6r-intern-projects4.vercel.app/

Backend API:
https://visionai-77c9.onrender.com

API Documentation:
https://visionai-77c9.onrender.com/docs

## 10. Conclusion

The VisionAI Object Detection System demonstrates the complete workflow of object detection, including pretrained inference, model fine-tuning, API integration, performance testing, ONNX conversion, and web deployment.

This Model Card provides transparent information about the model, intended use, performance observations, and limitations.