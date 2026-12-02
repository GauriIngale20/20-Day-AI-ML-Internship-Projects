import sys
import os
import time
from pathlib import Path

import psutil

# Locate the repository and Day-16 application.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DAY16_PATH = PROJECT_ROOT / "Day-16"

if str(DAY16_PATH) not in sys.path:
    sys.path.insert(0, str(DAY16_PATH))

from app.model_loader import load_model
from app.inference import run_inference


def get_memory_mb():
    """Return current Python process memory usage in MB."""
    process = psutil.Process(os.getpid())
    return process.memory_info().rss / (1024 * 1024)


def main():
    image_dir = (
        PROJECT_ROOT
        / "Day-11"
        / "data"
        / "coco8"
        / "images"
        / "val"
    )

    image_paths = sorted(image_dir.glob("*.jpg"))

    if not image_paths:
        raise FileNotFoundError(
            f"No validation images found in: {image_dir}"
        )

    print("\n========== REAL YOLO PERFORMANCE ==========")

    memory_before = get_memory_mb()
    print(f"Memory before loading : {memory_before:.2f} MB")

    # Measure actual model cold-start time.
    load_start = time.perf_counter()
    model = load_model()
    load_end = time.perf_counter()

    cold_start_ms = (load_end - load_start) * 1000
    memory_after_load = get_memory_mb()

    print(f"Model loading time    : {cold_start_ms:.2f} ms")
    print(f"Memory after loading  : {memory_after_load:.2f} MB")

    inference_times = []

    for image_path in image_paths:
        image_bytes = image_path.read_bytes()

        wall_start = time.perf_counter()
        result = run_inference(model, image_bytes)
        wall_end = time.perf_counter()

        inference_time = result["inference_time_ms"]
        wall_time = (wall_end - wall_start) * 1000

        inference_times.append(inference_time)

        print(f"\nImage                 : {image_path.name}")
        print(f"Detections            : {result['total_detections']}")
        print(f"Model inference       : {inference_time:.2f} ms")
        print(f"Total function time   : {wall_time:.2f} ms")

    memory_after_inference = get_memory_mb()

    average_inference = sum(inference_times) / len(inference_times)

    print("\n========== PERFORMANCE SUMMARY ==========")
    print(f"Images tested         : {len(image_paths)}")
    print(f"Average inference     : {average_inference:.2f} ms")
    print(f"Minimum inference     : {min(inference_times):.2f} ms")
    print(f"Maximum inference     : {max(inference_times):.2f} ms")
    print(f"Memory before loading : {memory_before:.2f} MB")
    print(f"Memory after loading  : {memory_after_load:.2f} MB")
    print(f"Memory after inference: {memory_after_inference:.2f} MB")
    print("==========================================")


if __name__ == "__main__":
    main()
