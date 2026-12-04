# VisionAI – Object Detection Studio

## Complete Project Documentation

## 1. Project Overview

VisionAI – Object Detection Studio is an AI-powered web application that detects and identifies objects in uploaded images using a fine-tuned YOLO object detection model.

The application provides an interactive interface where users can upload images, view detected objects, examine confidence scores and bounding boxes, check inference time, and download annotated images.

The system uses a React.js frontend, FastAPI backend, and ONNX Runtime for CPU-based model inference.

## 2. Project Objectives

The main objectives are:

- Develop a functional image object detection application.
- Integrate a fine-tuned YOLO model into a web application.
- Export the trained model into ONNX format.
- Perform CPU-based inference using ONNX Runtime.
- Build REST API endpoints using FastAPI.
- Develop an interactive frontend using React.js.
- Validate image uploads and handle invalid inputs.
- Deploy the frontend and backend online.
- Evaluate application behavior, performance, and limitations.

## 3. Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python, JavaScript |
| Frontend | React.js, Vite, HTML5, CSS3 |
| Backend | FastAPI, Uvicorn |
| Machine Learning | YOLO object detection |
| Model Format | ONNX |
| Inference Engine | ONNX Runtime |
| Image Processing | Pillow, NumPy |
| Testing | Pytest, HTTPX |
| Deployment | Vercel, Render |
| Version Control | Git, GitHub |

## 4. System Architecture

The application follows a frontend-backend architecture.

```text
                 USER
                   |
                   v
          React Frontend
              (Vercel)
                   |
                   | Image Upload
                   v
           FastAPI Backend
               (Render)
                   |
                   v
           Image Validation
                   |
                   v
          Image Preprocessing
                   |
                   v
             ONNX Runtime
                   |
                   v
          Fine-tuned YOLO Model
                   |
                   v
           Object Detection
                   |
                   v
           Detection Results
                   |
          +--------+---------+
          |        |         |
          v        v         v
        Labels  Confidence  Bounding Boxes
                   |
                   v
            Annotated Image
                   |
                   v
            React Frontend
                   |
                   v
          Display and Download
```

## 5. Project Structure

```text
Day-18/
|
|-- README.md
|-- .gitignore
|
|-- backend/
|   |-- .env.example
|   |-- requirements.txt
|   |
|   |-- app/
|   |   |-- __init__.py
|   |   |-- config.py
|   |   |-- inference.py
|   |   |-- main.py
|   |   |-- model_loader.py
|   |
|   |-- models/
|   |   |-- best.onnx
|   |
|   |-- tests/
|       |-- test_api.py
|
|-- docs/
|   |-- project_documentation.md
|
|-- frontend/
    |-- .env.example
    |-- index.html
    |-- package.json
    |-- package-lock.json
    |-- vite.config.js
    |
    |-- src/
        |-- App.jsx
        |-- App.css
        |-- index.css
        |-- main.jsx
        |
        |-- components/
        |   |-- Header.jsx
        |   |-- ImageUpload.jsx
        |   |-- ImagePreview.jsx
        |   |-- DetectionResults.jsx
        |   |-- StatsCards.jsx
        |
        |-- services/
            |-- api.js
```

## 6. Application Modules

### 6.1 Frontend Module

The frontend is developed using React.js and Vite.

Main components:

- Header.jsx – Displays the application header.
- ImageUpload.jsx – Handles image selection and upload.
- ImagePreview.jsx – Displays the uploaded image.
- DetectionResults.jsx – Displays object detection results.
- StatsCards.jsx – Shows detection statistics.
- App.jsx – Manages the main application interface.
- api.js – Handles communication with the backend API.

### 6.2 Backend Module

The backend is developed using FastAPI.

Main files:

- main.py – Defines API endpoints and request handling.
- config.py – Manages application configuration.
- inference.py – Performs image preprocessing and object detection.
- model_loader.py – Loads the ONNX model and configures inference.

### 6.3 Model Module

The application uses a fine-tuned YOLOv8 Nano object detection model.

The trained model was exported into ONNX format to support CPU-based inference through ONNX Runtime.

Model configuration:

| Parameter | Value |
|---|---|
| Model Architecture | YOLOv8 Nano |
| Model Format | ONNX |
| Input Dimensions | 320 × 320 |
| Confidence Threshold | 0.25 |
| Execution Provider | CPU |
| Supported Classes | 80 COCO categories |

## 7. Application Features

- Image upload using drag-and-drop or file browsing.
- JPG, JPEG, PNG, and WEBP support.
- Maximum upload size of 10 MB.
- AI-based object detection.
- Detection labels and confidence percentages.
- Bounding box visualization.
- Total detected object count.
- Inference time display.
- Annotated image preview.
- Annotated image download.
- Backend health monitoring.
- Responsive user interface.

## 8. Supported Object Categories

The model supports 80 object categories from the COCO dataset, including:

- People and vehicles.
- Animals and birds.
- Household objects.
- Food items.
- Sports equipment.
- Electronic devices.
- Furniture and accessories.

Objects outside the model's supported categories may not be recognized.

## 9. API Documentation

The backend exposes the following REST API endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Backend welcome response |
| GET | `/health` | Checks backend and model health |
| POST | `/predict` | Performs object detection |

### Object Detection Endpoint

**Endpoint:** `POST /predict`

**Request format:** `multipart/form-data`

**Parameter:** `file`

**Supported formats:** JPG, JPEG, PNG, WEBP.

The API returns a structured response containing:

- Success status.
- Total detected objects.
- Object class IDs and names.
- Confidence scores.
- Bounding box coordinates.
- Inference time.
- Base64-encoded annotated image.

Actual detection results depend on the uploaded image.

## 10. Installation and Execution

### Prerequisites

- Python 3.13
- Node.js and npm
- Git
- VS Code

### Step 1: Clone Repository

```bash
git clone https://github.com/GauriIngale20/20-Day-AI-ML-Internship-Projects.git
cd 20-Day-AI-ML-Internship-Projects/Day-18
```

### Step 2: Backend Setup

Open a terminal and navigate to the backend directory:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Start the backend:

```powershell
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Backend URL:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### Step 3: Frontend Setup

Open another terminal and navigate to the frontend directory:

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

Frontend URL:

`http://localhost:5173`

Make sure the backend is running before using object detection.

## 11. Environment Configuration

### Backend Environment Variables

File: `backend/.env`

```env
MODEL_PATH=models/best.onnx
CONFIDENCE_THRESHOLD=0.25
FRONTEND_ORIGINS=http://localhost:5173
```

| Variable | Description |
|---|---|
| MODEL_PATH | Path to the ONNX model |
| CONFIDENCE_THRESHOLD | Minimum confidence threshold |
| FRONTEND_ORIGINS | Allowed frontend origins for CORS |

### Frontend Environment Variables

File: `frontend/.env`

```env
VITE_API_BASE_URL=http://localhost:8000
```

This variable specifies the backend API base URL.

For production deployment, configure the frontend environment variable with the deployed Render backend URL.

Do not commit private environment files or credentials.

## 12. Testing and Validation

Automated backend tests are implemented using Pytest and FastAPI TestClient.

Run tests from the backend directory:

```powershell
python -m pytest tests -v
```

### Test Cases

1. Home endpoint testing.
2. Backend health endpoint testing.
3. Valid image upload and prediction.
4. Unsupported image format validation.
5. Empty image upload validation.

**Verified Day-18 backend test result: 5 passed.**

The deployed Render API health endpoint was also checked successfully, and the model was reported as loaded.

The live application was tested with image uploads and object detection.

The tests verify API behavior and input handling. They do not prove that every object prediction is correct.

## 13. Deployment Details

The application is deployed using Vercel for the frontend and Render for the backend.

### 13.1 Frontend Deployment – Vercel

**Live Application:**

https://visionai-object-detection-studio.vercel.app/

Production environment variable:

```env
VITE_API_BASE_URL=https://visionai-77c9.onrender.com
```

### 13.2 Backend Deployment – Render

**Production Backend:**

https://visionai-77c9.onrender.com

**API Documentation:**

https://visionai-77c9.onrender.com/docs

**Health Check:**

https://visionai-77c9.onrender.com/health

Production environment variables:

```env
MODEL_PATH=models/best.onnx
CONFIDENCE_THRESHOLD=0.25
FRONTEND_ORIGINS=https://visionai-object-detection-studio.vercel.app
```

The deployed frontend communicates with the backend through REST API requests.

## 14. Performance and Optimization

The original PyTorch-based backend exceeded the memory limit of the Render Free instance.

To address this deployment limitation, the model was exported to ONNX format and inference was migrated to ONNX Runtime.

Optimization techniques include:

- ONNX model export with 320 × 320 input dimensions.
- CPU-based ONNX inference.
- Single-threaded execution configuration.
- Reduced image preprocessing dimensions.
- Lightweight bounding box visualization.
- Reduced annotated image JPEG quality.
- Temporary inference data cleanup.

### Recorded Performance Measurements

| Metric | Observed Result |
|---|---:|
| Model Loading Time | 99.69 ms |
| First Image Inference | 5477.61 ms |
| Average Inference – All 4 Images | 1465.35 ms |
| Average Inference – Last 3 Images | 127.93 ms |
| Memory After Inference | 387.07 MB |

The first inference was significantly slower, possibly due to model warm-up and execution overhead.

A separate live API test recorded an inference time of 287.19 ms for one sample request. This is a sample result, not a general performance guarantee.

The Day-17 mocked API latency measurement of 6.50 ms represents mocked response latency, not actual model inference time.

Inference time may vary depending on image size, server load, and available computing resources.

**Hosting Note:** Render Free instances may spin down after inactivity, which can cause a delay on the first request.

## 15. Robustness and Limitations

Potential failure scenarios include:

- Blurry or low-resolution images.
- Poor lighting conditions.
- Partially hidden objects.
- Very small objects.
- Complex backgrounds.
- Unusual camera angles.
- Objects outside the supported 80 COCO classes.
- Invalid or corrupted image files.

These are potential limitations and have not all been independently tested.

Other limitations:

- The available dataset is small.
- Detection performance may vary across environments.
- False positives and false negatives are possible.
- Comprehensive fairness and bias evaluation has not been performed.
- Automated API tests do not establish complete model correctness.

The application should be treated as an educational and demonstration system, not as a validated critical-use solution.

## 16. Future Improvements

Possible future enhancements include:

1. Add detection history.
2. Implement batch image processing.
3. Support video object detection.
4. Add object-wise analytics and visualizations.
5. Provide adjustable confidence thresholds.
6. Evaluate performance on larger and more diverse datasets.
7. Measure precision, recall, and mAP on a suitable test dataset.
8. Improve inference speed and memory efficiency.
9. Add user authentication and detection history storage.

## 17. Project Outcome

VisionAI demonstrates the integration of computer vision, machine learning inference, REST API development, and frontend technologies into a complete deployed web application.

The project includes:

- Fine-tuned YOLO object detection.
- ONNX model export and CPU inference.
- FastAPI backend integration.
- React-based user interface.
- Image upload and annotated result generation.
- Automated API testing.
- Live deployment using Render and Vercel.

The application was