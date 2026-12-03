# VisionAI – Object Detection Studio

An AI-powered web application that detects objects in uploaded images using a YOLO model and ONNX Runtime. The application provides object labels, confidence scores, bounding boxes, inference time, and downloadable annotated images through a responsive web interface.

## Live Application

- **Frontend:** https://visionai-object-detection-studio-lqx0ovw6r-intern-projects4.vercel.app/
- **Backend API:** https://visionai-77c9.onrender.com
- **API Documentation:** https://visionai-77c9.onrender.com/docs
- **Health Check:** https://visionai-77c9.onrender.com/health

## Project Overview

VisionAI allows users to upload images and perform real-time object detection through a simple and interactive web interface.

The application uses an ONNX-exported YOLO model with ONNX Runtime for CPU-based inference. It is designed to provide efficient object detection while reducing backend memory requirements.

## Key Features

- Upload images using drag-and-drop or file browsing.
- Support for JPG, JPEG, PNG, and WEBP image formats.
- Maximum upload size of 10 MB.
- AI-powered object detection using YOLO and ONNX Runtime.
- Detection of objects from 80 supported COCO classes.
- Display object names and confidence percentages.
- Draw bounding boxes around detected objects.
- Display total detected object count.
- Show model inference time.
- Preview annotated images.
- Download annotated detection results.
- Responsive and user-friendly dashboard.
- Backend health monitoring.
- REST API integration using FastAPI.

## Technology Stack

### Frontend
- React.js
- JavaScript
- Vite
- HTML5
- CSS3

### Backend
- Python
- FastAPI
- Uvicorn
- ONNX Runtime
- NumPy
- Pillow
- Python-dotenv

### AI / Machine Learning
- YOLO object detection model
- ONNX model format
- CPU-based ONNX inference
- Image preprocessing
- Bounding box visualization

### Testing and Deployment
- Pytest
- HTTPX
- Render – Backend Hosting
- Vercel – Frontend Hosting
- Git and GitHub

## Supported Object Classes

The model supports 80 COCO object categories:

Person, Bicycle, Car, Motorcycle, Airplane, Bus, Train, Truck, Boat, Traffic Light, Fire Hydrant, Stop Sign, Parking Meter, Bench, Bird, Cat, Dog, Horse, Sheep, Cow, Elephant, Bear, Zebra, Giraffe, Backpack, Umbrella, Handbag, Tie, Suitcase, Frisbee, Skis, Snowboard, Sports Ball, Kite, Baseball Bat, Baseball Glove, Skateboard, Surfboard, Tennis Racket, Bottle, Wine Glass, Cup, Fork, Knife, Spoon, Bowl, Banana, Apple, Sandwich, Orange, Broccoli, Carrot, Hot Dog, Pizza, Donut, Cake, Chair, Couch, Potted Plant, Bed, Dining Table, Toilet, TV, Laptop, Mouse, Remote, Keyboard, Cell Phone, Microwave, Oven, Toaster, Sink, Refrigerator, Book, Clock, Vase, Scissors, Teddy Bear, Hair Drier, and Toothbrush.

**Note:** The application accepts different valid images, but detection is limited to the 80 categories supported by the model. Objects outside these categories may not be recognized.

## Project Architecture

```text
User
  |
  v
React Frontend (Vercel)
  |
  | Image Upload (HTTP POST)
  v
FastAPI Backend (Render)
  |
  v
Image Validation
  |
  v
ONNX Runtime
  |
  v
YOLO Object Detection Model
  |
  v
Detection Results
  |
  +-- Object Names
  +-- Confidence Scores
  +-- Bounding Boxes
  +-- Inference Time
  +-- Annotated Image
  |
  v
React Frontend
  |
  v
Display and Download Results
```

## Project Structure

```text
Day-18/
│
├── README.md
├── .gitignore
│
├── backend/
│   ├── .env.example
│   ├── requirements.txt
│   │
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── inference.py
│   │   ├── main.py
│   │   └── model_loader.py
│   │
│   ├── models/
│   │   └── best.onnx
│   │
│   └── tests/
│       └── test_api.py
│
├── docs/
│   └── project_documentation.md
│
└── frontend/
    ├── .env.example
    ├── index.html
    ├── package.json
    ├── package-lock.json
    ├── vite.config.js
    │
    └── src/
        ├── App.jsx
        ├── App.css
        ├── index.css
        ├── main.jsx
        │
        ├── components/
        │   ├── Header.jsx
        │   ├── ImageUpload.jsx
        │   ├── ImagePreview.jsx
        │   ├── DetectionResults.jsx
        │   └── StatsCards.jsx
        │
        └── services/
            └── api.js
```

## Installation and Setup

### Prerequisites

- Python 3.13
- Node.js and npm
- Git
- VS Code

### 1. Clone the Repository

```bash
git clone https://github.com/GauriIngale20/20-Day-AI-ML-Internship-Projects.git
```

Navigate to the project:

```bash
cd 20-Day-AI-ML-Internship-Projects/Day-18
```

### 2. Backend Setup

Open a terminal and navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create the environment file:

```powershell
Copy-Item .env.example .env
```

Start the FastAPI backend:

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create the environment file:

```powershell
Copy-Item .env.example .env
```

Start the frontend:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

Make sure the backend is running before using the detection feature.

## Environment Variables

### Backend Configuration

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

### Frontend Configuration

File: `frontend/.env`

```env
VITE_API_BASE_URL=http://localhost:8000
```

This variable specifies the backend API base URL.

For production deployment, configure the frontend environment variable with the deployed Render backend URL.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome message |
| GET | `/health` | Check backend and model health |
| POST | `/predict` | Perform object detection on an uploaded image |

### Object Detection API

**Endpoint:**

```text
POST /predict
```

**Request:**

- Content-Type: `multipart/form-data`
- Parameter: `file`
- Accepted formats: JPG, JPEG, PNG, WEBP

**Example Response:**

```json
{
  "success": true,
  "total_objects": 4,
  "inference_time": 0.2872,
  "inference_time_ms": 287.19,
  "detections": [
    {
      "class_id": 0,
      "class_name": "person",
      "confidence": 0.8507,
      "confidence_percent": 85.07,
      "bounding_box": [
        1637.81,
        2017.59,
        2161.92,
        3469.51
      ]
    }
  ],
  "annotated_image": "data:image/jpeg;base64,..."
}
```

The example shows the response structure; actual detections depend on the uploaded image.

## Testing

Automated backend tests are implemented using Pytest and FastAPI TestClient.

Run tests from the backend directory:

```bash
python -m pytest tests -v
```

### Test Cases

- Home endpoint testing.
- Backend health endpoint testing.
- Valid image upload and prediction.
- Unsupported image format validation.
- Empty image upload validation.

**Verified Test Result:**

```text
5 passed
```

The ONNX backend was also tested successfully through the local Swagger interface and deployed Render API.

## Deployment

### Backend – Render

The FastAPI backend is deployed on Render.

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
FRONTEND_ORIGINS=https://visionai-object-detection-studio-lqx0ovw6r-intern-projects4.vercel.app
```

### Frontend – Vercel

The React frontend is deployed on Vercel.

**Live Application:**

https://visionai-object-detection-studio-lqx0ovw6r-intern-projects4.vercel.app/

Production environment variable:

```env
VITE_API_BASE_URL=https://visionai-77c9.onrender.com
```

## Performance and Optimization

The original PyTorch-based backend exceeded the memory limit of the Render Free instance.

To reduce memory consumption, the model was exported to ONNX format and the backend inference implementation was migrated to ONNX Runtime.

Optimization techniques include:

- ONNX model export with 320 × 320 input dimensions.
- CPU-based ONNX inference.
- Single-threaded execution configuration.
- Reduced image preprocessing dimensions.
- Lightweight bounding box visualization.
- Reduced annotated image JPEG quality.
- Temporary inference data cleanup.

**Sample live API result from testing:**

| Metric | Observed Result |
|---|---:|
| API Status | 200 OK |
| Detected Objects | 4 |
| Inference Time | 287.19 ms |
| Model Format | ONNX |
| Execution Provider | CPU |

Inference time depends on image size, server load, and available computing resources.

**Hosting Note:** Render Free instances may spin down after inactivity, which can cause a delay on the first request.

## Future Improvements

- Add detection history.
- Support batch image processing.
- Add video object detection.
- Provide object-wise analytics and visualizations.
- Add confidence threshold controls.
- Improve inference performance.
- Add user authentication and detection history storage.

## Project Outcome

VisionAI demonstrates the integration of computer vision, machine learning inference, REST API development, and modern frontend technologies into a complete deployed web application.

The project successfully combines React, FastAPI, YOLO, and ONNX Runtime to provide an interactive object detection experience.


