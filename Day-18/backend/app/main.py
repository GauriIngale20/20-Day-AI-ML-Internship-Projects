import logging
from contextlib import asynccontextmanager
from io import BytesIO

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError

from app.config import (
    ALLOWED_EXTENSIONS,
    APP_NAME,
    APP_VERSION,
    FRONTEND_ORIGINS,
    MAX_FILE_SIZE,
)
from app.inference import detect_objects
from app.model_loader import load_model

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load the YOLO model when the API starts."""
    load_model()
    logger.info("VisionAI model startup completed.")
    yield


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="AI-powered object detection using a trained YOLO model.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def home():
    return {
        "message": "Welcome to VisionAI Object Detection Studio",
        "status": "running",
        "version": APP_VERSION,
    }


@app.get("/health")
async def health():
    model_loaded = load_model.cache_info().currsize > 0

    return {
        "status": "healthy" if model_loaded else "unhealthy",
        "model_loaded": model_loaded,
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    """Accept an image and return YOLO detection results."""

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No filename provided.",
        )

    extension = "." + file.filename.rsplit(".", 1)[-1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported image format. Use JPG, JPEG, PNG or WEBP.",
        )

    contents = await file.read(MAX_FILE_SIZE + 1)

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty.",
        )

    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Image size must not exceed 10 MB.",
        )

    try:
        image = Image.open(BytesIO(contents))
        image.verify()

        image = Image.open(BytesIO(contents))
        image.load()

    except (UnidentifiedImageError, OSError, ValueError):
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted image file.",
        )

    try:
        return detect_objects(image)

    except Exception:
        logger.exception("Object detection failed.")
        raise HTTPException(
            status_code=500,
            detail="Object detection failed. Please try again.",
        )

