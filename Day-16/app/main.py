
import logging
from contextlib import asynccontextmanager
from io import BytesIO

from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from PIL import Image, UnidentifiedImageError

from app.inference import run_inference
from app.model_loader import load_model
from app.schemas import PredictionResponse


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load the YOLO model once when the API starts."""
    app.state.model = load_model()
    logger.info("YOLO model loaded successfully.")

    try:
        yield
    finally:
        app.state.model = None
        logger.info("YOLO model unloaded.")


app = FastAPI(
    title="YOLO Object Detection API",
    description="Upload an image and receive object detections in JSON.",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/health")
def health_check(request: Request):
    """Check API and model availability."""
    model_loaded = getattr(request.app.state, "model", None) is not None

    return {
        "status": "ok" if model_loaded else "not_ready",
        "model_loaded": model_loaded
    }


@app.post("/predict", response_model=PredictionResponse)
async def predict_image(file: UploadFile = File(...)):
    """Accept an image and return YOLO detections."""

    model = getattr(app.state, "model", None)

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Detection model is not available."
        )

    if file.content_type not in (
        "image/jpeg",
        "image/png",
        "image/webp"
    ):
        raise HTTPException(
            status_code=415,
            detail="Only JPEG, PNG and WEBP images are supported."
        )

    try:
        image_bytes = await file.read(MAX_FILE_SIZE + 1)
    finally:
        await file.close()

    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    if len(image_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Maximum file size is 10 MB."
        )

    try:
        with Image.open(BytesIO(image_bytes)) as image:
            image.verify()

    except (UnidentifiedImageError, OSError, ValueError):
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is not a valid image."
        )

    try:
        result = run_inference(model, image_bytes)

    except Exception:
        logger.exception("Image inference failed.")

        raise HTTPException(
            status_code=500,
            detail="Image inference failed. Please try another image."
        )

    return {
        "filename": file.filename or "uploaded_image",
        **result
    }
