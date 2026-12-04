# Final Presentation Outline – VisionAI Object Detection Studio

## Slide 1: Title

**VisionAI Object Detection Studio**

Final Capstone Project  
20-Day AI/ML Internship

## Slide 2: Project Introduction

- AI-powered object detection web application.
- Uses a fine-tuned YOLOv8n model.
- Detects and identifies objects in uploaded images.
- Displays object labels, confidence scores, and bounding boxes.

## Slide 3: Problem Statement

- Object detection helps identify and locate objects in images.
- Users need a simple interface to perform object detection.
- This project provides an accessible web application for image-based detection.

## Slide 4: Technologies Used

- Python
- YOLOv8n
- ONNX Runtime
- FastAPI
- React.js
- JavaScript
- Vite
- Pytest
- Vercel
- Render

## Slide 5: System Architecture

**Frontend → FastAPI Backend → ONNX Runtime → Detection Results → Frontend**

- React frontend handles image uploads.
- FastAPI processes prediction requests.
- ONNX Runtime performs object detection.
- Results are returned and displayed in the frontend.

## Slide 6: Application Features

- Image upload.
- Object detection.
- Confidence score display.
- Bounding box visualization.
- Total object count.
- Inference time display.
- Annotated image preview and download.

## Slide 7: Dataset and Evaluation

**Day-11 Dataset Quality Analysis**

- 8 images.
- 4 training images.
- 4 validation images.
- 30 annotated objects.
- 0 invalid annotation images.
- 0 missing annotation images.

**Day-12 Sample Inference**

- 2 sample images.
- 9 total detections.
- 4 unique detected classes.

These are dataset QA and sample inference results, not final model accuracy metrics.

## Slide 8: Testing and Validation

- Day-18 backend tests: 5 passed.
- Day-19 documentation tests: 15 passed.
- Frontend production build: Successful.
- Backend health check: Healthy.
- Live object detection: Successfully demonstrated.

## Slide 9: Deployment

**Frontend:**  
https://visionai-object-detection-studio.vercel.app/

**Backend:**  
https://visionai-77c9.onrender.com

**API Documentation:**  
https://visionai-77c9.onrender.com/docs

## Slide 10: Technical Trade-off

**PyTorch vs ONNX Runtime**

- Original PyTorch backend exceeded the Render Free memory limit.
- Model was exported to ONNX format.
- ONNX Runtime enabled CPU-based deployment.
- Additional export and integration work was required.

## Slide 11: Potential Failure and Limitations

- Small objects may be missed.
- Blurred images can reduce detection quality.
- Partially hidden objects may not be detected.
- Predictions may contain false positives or false negatives.
- The model supports a fixed set of 80 COCO classes.

## Slide 12: Future Improvements

- Evaluate on more diverse images.
- Measure precision, recall, and mAP.
- Improve small-object detection.
- Add batch image processing.
- Add video detection.
- Improve inference performance.
- Add detection history and analytics.

## Slide 13: Conclusion

- Successfully integrated a computer vision model into a web application.
- Developed frontend and backend components.
- Implemented ONNX Runtime inference.
- Deployed and demonstrated the application.
- Identified limitations and future improvements.

## Slide 14: Thank You

**Thank You!**

VisionAI Object Detection Studio