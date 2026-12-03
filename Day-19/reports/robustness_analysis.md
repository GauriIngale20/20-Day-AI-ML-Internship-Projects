# Robustness Analysis – VisionAI Object Detection System

## 1. Introduction

This report evaluates the robustness and reliability of the VisionAI Object Detection System developed during the 20-Day AI/ML Internship.

The analysis considers dataset annotation quality, object detection behavior, API validation, inference performance, and deployment limitations.

## 2. Dataset Quality Analysis

The Day-11 project used the COCO8 dataset.

| Metric | Result |
|---|---:|
| Total images | 8 |
| Training images | 4 |
| Validation images | 4 |
| Total annotated objects | 30 |
| Valid annotation images | 8 |
| Invalid annotation images | 0 |
| Missing annotation images | 0 |

The annotation quality checks confirmed valid YOLO bounding box formats and class IDs within the supported range.

## 3. Object Detection Analysis

The Day-12 project used a pretrained YOLOv8 Nano model.

| Metric | Result |
|---|---:|
| Images processed | 2 |
| Total objects detected | 9 |
| Unique detected classes | 4 |
| Most detected class | Person |

The system generated bounding boxes, confidence scores, annotated images, and detection summary reports.

## 4. API Robustness Testing

The Day-16 FastAPI application was tested for valid and invalid inputs.

| Test Scenario | Expected Behavior |
|---|---|
| Valid image upload | Return detection results |
| Unsupported image format | Reject the request |
| Invalid image content | Return validation error |
| Empty file upload | Reject the request |
| File larger than 10 MB | Reject the request |
| Model unavailable | Return service error |
| Empty detection result | Return valid empty detection response |

### Test Results

- Day-16 automated tests: 10 passed.
- Day-17 automated tests: 7 passed.

These tests verify API behavior and input validation. They do not establish perfect detection accuracy.

## 5. Performance Robustness

Day-17 benchmark results using the fine-tuned YOLOv8n model:

| Metric | Result |
|---|---:|
| Model loading time | 99.69 ms |
| First image inference | 5477.61 ms |
| Average inference (all 4 images) | 1465.35 ms |
| Average inference (last 3 images) | 127.93 ms |
| Memory after inference | 387.07 MB |

The first inference was significantly slower, likely because of model warm-up and execution overhead.

The measurements show that inference latency can vary between requests.

## 6. API Latency Analysis

The Day-17 performance test measured mocked API response latency.

| Metric | Result |
|---|---:|
| Total requests | 10 |
| Average latency | 6.50 ms |
| Minimum latency | 4.50 ms |
| Maximum latency | 9.76 ms |

These measurements represent mocked API response latency and must not be interpreted as actual YOLO inference time.

## 7. Potential Failure Scenarios

The following situations may affect detection performance:

- Blurry or low-resolution images.
- Poor lighting conditions.
- Partially hidden objects.
- Very small objects.
- Objects outside the supported 80 COCO classes.
- Unusual camera angles.
- Complex backgrounds.
- Incorrect or corrupted image files.

These are potential limitations and have not all been independently tested.

## 8. Robustness Improvements

Possible improvements include:

1. Increase training dataset diversity.
2. Include more examples of difficult lighting conditions.
3. Evaluate detection performance on unseen images.
4. Monitor false positives and false negatives.
5. Test different image resolutions.
6. Optimize model inference and memory usage.
7. Maintain input validation and error handling.
8. Regularly evaluate model performance.

## 9. Known Limitations

- The available dataset is small and is not sufficient to establish broad real-world reliability.
- No comprehensive fairness or bias evaluation has been performed.
- Detection results depend on image quality and object visibility.
- Performance may vary across hardware and deployment environments.
- Automated tests validate application behavior, not complete model correctness.

## 10. Conclusion

The robustness analysis documents the available dataset checks, API test results, and actual model performance measurements.

The system demonstrates a functional object detection workflow, but further testing with larger and more diverse datasets is necessary before using it in critical real-world applications.