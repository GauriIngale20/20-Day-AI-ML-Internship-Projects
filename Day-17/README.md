# Day 17 - Testing and Performance

## Project Overview

This project focuses on testing the Day-16 FastAPI object detection application and measuring its performance using the fine-tuned YOLOv8n model.

## Objectives

- Perform automated API testing using pytest.
- Test valid and invalid image uploads.
- Validate API response structure.
- Test empty detection results.
- Measure API response latency.
- Measure actual model loading time, inference latency, and memory usage.

## Project Structure

```text
Day-17/
├── benchmarks/
│   └── benchmark_real_model.py
├── reports/
│   └── performance_note.md
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_api.py
│   └── test_performance.py
├── README.md
└── requirements.txt
```

## Testing

Run all automated tests:

```bash
python -m pytest Day-17/tests -v -s
```

Test coverage includes:
- Valid image upload
- Unsupported file type
- Invalid image content
- Empty file upload
- API response structure
- Empty detection result
- API response latency

## Real Model Benchmark

Run the actual YOLOv8 performance benchmark:

```bash
python Day-17/benchmarks/benchmark_real_model.py
```

The benchmark measures:
- Model loading time
- Actual inference latency
- Detection count
- Process memory usage

The benchmark uses the trained model from Day-14 and validation images from Day-11.

## Performance Results

- Automated tests: 7 passed
- Model loading time: 99.69 ms
- Average inference time across four images: 1465.35 ms
- Average inference time after the first run: 127.93 ms
- Memory after inference: 387.07 MB

See `reports/performance_note.md` for detailed measurements.

## Conclusion

Day-17 successfully implements automated API tests and real-model performance benchmarking for the object detection application.
