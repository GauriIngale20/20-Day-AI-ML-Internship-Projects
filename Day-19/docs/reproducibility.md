# Reproducibility Guide – VisionAI Object Detection System

## 1. Introduction

This guide explains how to set up, execute, and test the object detection projects developed during the 20-Day AI/ML Internship.

The repository contains separate projects for dataset analysis, YOLO inference, model fine-tuning, API development, performance testing, and web deployment.

## 2. Prerequisites

Required software:

- Python
- Git
- Visual Studio Code
- Node.js and npm (for the Day-18 frontend)
- Windows, Linux, or macOS

A compatible environment is required for installing the machine learning dependencies.

## 3. Repository Setup

Clone the GitHub repository:

```bash
git clone https://github.com/GauriIngale20/20-Day-AI-ML-Internship-Projects.git
```

Navigate into the project:

```bash
cd 20-Day-AI-ML-Internship-Projects
```

## 4. Python Environment Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies required by an individual project.

Example for Day 16:

```powershell
python -m pip install -r .\Day-16\requirements.txt
```

Example for Day 17:

```powershell
python -m pip install -r .\Day-17\requirements.txt
```

Note: Different project days may require different dependencies and compatible package versions. Use the relevant requirements file for each project.

## 5. Running Day-16 FastAPI Application

Install dependencies:

```powershell
python -m pip install -r .\Day-16\requirements.txt
```

Start the API from the repository root:

```powershell
python -m uvicorn app.main:app --app-dir .\Day-16 --host 127.0.0.1 --port 8000
```

Open Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

Available endpoints:

- GET `/health`
- POST `/predict`

The Day-14 fine-tuned model weights must be available at the expected path.

## 6. Running Day-17 Tests

Run automated tests:

```powershell
python -m pytest .\Day-17\tests -v -s
```

Run the real model benchmark:

```powershell
python .\Day-17\benchmarks\benchmark_real_model.py
```

The benchmark requires the fine-tuned model weights and validation images.

## 7. Day-18 Deployment Architecture

The Day-18 VisionAI application contains:

### Frontend
- React.js
- Vite
- JavaScript
- HTML and CSS

### Backend
- Python
- FastAPI
- Uvicorn
- ONNX Runtime
- NumPy
- Pillow

### Model

The deployed application uses the ONNX model:

```text
backend/models/best.onnx
```

The deployment uses a 320 × 320 input size and a confidence threshold of 0.25.

## 8. Deployment URLs

Frontend:

https://visionai-object-detection-studio-lqx0ovw6r-intern-projects4.vercel.app/

Backend:

https://visionai-77c9.onrender.com

API Documentation:

https://visionai-77c9.onrender.com/docs

Health Check:

https://visionai-77c9.onrender.com/health

Note: The hosted application depends on the availability of the frontend and backend services. Render free instances may take time to wake up after inactivity.

## 9. Reproducibility Considerations

For consistent results:

- Use the correct model weights.
- Use the appropriate project requirements file.
- Keep the same confidence threshold.
- Use the documented input dimensions.
- Record the Python and package versions.
- Use the same validation dataset when comparing benchmark results.
- Distinguish actual model inference latency from mocked API latency.

Exact performance measurements may vary depending on hardware, software versions, and runtime conditions.

## 10. Known Requirements and Limitations

- The Day-14 model weights are required for Day-16 and Day-17 local execution.
- The Day-11 validation images are needed for the benchmark workflow.
- The Day-18 deployment requires the ONNX model file.
- Python dependencies may differ between project days.
- Hosted service availability is not guaranteed.

## 11. Conclusion

This guide provides the basic setup, execution, testing, and deployment information needed to reproduce the VisionAI object detection workflow.

Following these instructions helps developers understand the project structure and repeat the documented experiments.