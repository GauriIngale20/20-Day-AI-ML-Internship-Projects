# Day 17 - Performance and Latency Report

## 1. Test Environment

- Model: Fine-tuned YOLOv8n
- Model weights: Day-14 `best.pt`
- Model file size: 6,540,074 bytes (approximately 6.54 MB)
- Dataset: COCO8 validation images
- Images tested: 4

## 2. Model Loading Performance

| Metric | Result |
|---|---:|
| Memory before loading | 214.13 MB |
| Model loading time | 99.69 ms |
| Memory after loading | 232.86 MB |

## 3. Actual Inference Performance

| Image | Detections | Inference Time |
|---|---:|---:|
| 000000000036.jpg | 2 | 5477.61 ms |
| 000000000042.jpg | 2 | 152.67 ms |
| 000000000049.jpg | 8 | 114.82 ms |
| 000000000061.jpg | 2 | 116.30 ms |

### Summary

- Total detections: 14
- Average inference time (all 4 images): 1465.35 ms
- Average inference time (last 3 images): 127.93 ms
- Minimum inference time: 114.82 ms
- Maximum inference time: 5477.61 ms

The first inference was significantly slower, likely due to initial model warm-up and execution overhead. The remaining three images had much lower inference times.

## 4. Memory Usage

| Stage | Memory Usage |
|---|---:|
| Before model loading | 214.13 MB |
| After model loading | 232.86 MB |
| After inference | 387.07 MB |

Memory usage increased during model execution and inference.

## 5. API Performance Test

The automated performance test sent 10 requests using mocked inference.

- Total requests: 10
- Average API response latency: 6.50 ms
- Minimum latency: 4.50 ms
- Maximum latency: 9.76 ms

Note: These measurements represent mocked API response latency, not actual YOLO inference performance.

## 6. Conclusion

The Day-17 performance benchmark successfully measured model loading time, real inference latency, API response latency, and process memory usage.

The results demonstrate that initial inference can take significantly longer than subsequent predictions. The benchmark also confirms that the API testing workflow and actual model performance should be measured separately.
