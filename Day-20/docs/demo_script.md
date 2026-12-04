# Live Demo Script – VisionAI Object Detection Studio

## 1. Introduction

Hello everyone.

Today, I am going to present my final capstone project, **VisionAI Object Detection Studio**.

It is an AI-powered web application that detects objects in uploaded images using a fine-tuned YOLOv8n object detection model.

The main objective of this project is to demonstrate how a computer vision model can be integrated into a complete web application.

## 2. Problem Statement

Object detection is an important computer vision task used to identify and locate objects in images.

My project provides a simple web interface where users can upload an image and view the detected objects, confidence scores, and bounding boxes.

## 3. Technology Stack

The project uses:

- Python for backend development.
- YOLOv8n for object detection.
- ONNX Runtime for model inference.
- FastAPI for API development.
- React.js and Vite for the frontend.
- Vercel for frontend deployment.
- Render for backend deployment.

## 4. Live Application Demonstration

**Live Application:**  
https://visionai-object-detection-studio.vercel.app/

Demonstration steps:

1. Open the application.
2. Select an image from the computer.
3. Upload the image.
4. Start object detection.
5. Show the detected object names.
6. Explain the confidence scores.
7. Show bounding boxes around detected objects.
8. Display inference time.
9. Preview and download the annotated image.

## 5. Backend and API Demonstration

The backend is developed using FastAPI.

**Backend URL:**  
https://visionai-77c9.onrender.com

**API Documentation:**  
https://visionai-77c9.onrender.com/docs

Important API endpoints:

- `GET /` – Provides backend information.
- `GET /health` – Checks backend health and model availability.
- `POST /predict` – Performs object detection on an uploaded image.

## 6. Model and Deployment Explanation

The project uses a fine-tuned YOLOv8n object detection model.

Initially, the backend used the PyTorch model. However, it exceeded the memory limit of the Render Free environment.

To solve this issue, the model was exported to ONNX format and integrated with ONNX Runtime for CPU-based inference.

The frontend is deployed on Vercel, while the backend is deployed on Render.

## 7. Testing and Validation

The project was validated through:

- Backend API tests.
- Documentation tests.
- Frontend production build.
- Backend health check.
- Live image upload and object detection.

Recorded validation results:

- Day-18 backend tests: 5 passed.
- Day-19 documentation tests: 15 passed.
- Frontend production build: Successful.
- Live application: Successfully demonstrated.

## 8. One Potential Failure Scenario

One potential failure scenario is detecting a small or partially hidden object.

The model may miss an object when its visibility is poor, its resolution is low, or it is covered by another object.

This is a potential limitation of the system, not a separately verified failure case.

## 9. One Technical Trade-off

An important technical trade-off was choosing ONNX Runtime instead of running the original PyTorch model in the deployed backend.

The PyTorch backend exceeded the Render Free memory limit.

Exporting the model to ONNX allowed CPU-based inference with a more deployment-friendly setup. However, it also required an additional model-export and integration process.

## 10. One Next Experiment

My next experiment would be to evaluate the model on a larger collection of unseen images.

I would compare confidence thresholds such as:

- 0.25
- 0.35
- 0.50
- 0.65

Using ground-truth annotations, I would compare precision, recall, and mAP to understand how the confidence threshold affects detection quality.

This is planned future work, not a completed experiment.

## 11. Conclusion

Through this internship, I gained practical experience in computer vision, model training, preprocessing, inference, API development, frontend integration, testing, and deployment.

This project helped me understand how an AI model can be converted into a usable web application.

Thank you.