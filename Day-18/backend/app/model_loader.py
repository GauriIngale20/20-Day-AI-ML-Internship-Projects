import ast
from functools import lru_cache

import onnxruntime as ort

from app.config import MODEL_PATH


@lru_cache(maxsize=1)
def load_model():
    """Load and cache the ONNX model using CPU execution."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"ONNX model not found at: {MODEL_PATH}"
        )

    # Configure ONNX Runtime for low-memory CPU inference
    session_options = ort.SessionOptions()
    session_options.intra_op_num_threads = 1
    session_options.inter_op_num_threads = 1
    session_options.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
    session_options.enable_mem_pattern = False
    session_options.enable_cpu_mem_arena = False
    session_options.graph_optimization_level = (
        ort.GraphOptimizationLevel.ORT_ENABLE_BASIC
    )

    # Load ONNX model
    session = ort.InferenceSession(
        str(MODEL_PATH),
        sess_options=session_options,
        providers=["CPUExecutionProvider"],
    )

    # Read class names saved in ONNX metadata
    metadata = session.get_modelmeta().custom_metadata_map
    raw_names = metadata.get("names")

    if not raw_names:
        raise RuntimeError("Class names are missing from ONNX model metadata.")

    names_data = ast.literal_eval(raw_names)
    class_names = {
        int(class_id): str(class_name)
        for class_id, class_name in names_data.items()
    }

    print(f"ONNX model loaded successfully: {MODEL_PATH.name}")
    print(f"ONNX classes available: {len(class_names)}")

    return session, class_names
