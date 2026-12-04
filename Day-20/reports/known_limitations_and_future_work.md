# Known Limitations and Future Work

## 1. Project Overview

VisionAI Object Detection Studio is an AI-powered web application that uses a fine-tuned YOLOv8n model to detect objects in uploaded images.

Although the application has been successfully deployed and demonstrated, some limitations remain.

## 2. Known Limitations

### 2.1 Image Quality

Detection performance may decrease when images are:

- Blurred.
- Low resolution.
- Poorly illuminated.
- Visually unclear.

### 2.2 Small and Occluded Objects

Small objects or objects partially hidden behind other objects may not be detected correctly.

### 2.3 Fixed Object Classes

The model supports 80 COCO object classes. It cannot reliably identify objects outside its supported classes.

### 2.4 False Positives and False Negatives

The model may sometimes identify an object incorrectly or fail to detect an existing object.

### 2.5 Hardware and Performance

Inference time depends on the available hardware and image characteristics.

The deployed backend uses CPU-based ONNX Runtime inference. The Render Free instance may also spin down after inactivity, increasing the first request's response time.

### 2.6 Limited Evaluation

The project does not yet include a comprehensive model accuracy evaluation using a large, diverse, independently labelled dataset.

Precision, recall, and mAP require further evaluation.

### 2.7 Fairness and Bias

A comprehensive fairness and bias evaluation has not been completed. Model predictions should not be treated as guaranteed facts.

## 3. Future Work

### 3.1 Dataset Improvements

- Collect more diverse images.
- Include different lighting conditions.
- Include different object sizes and backgrounds.
- Add challenging and partially occluded examples.

### 3.2 Model Evaluation

- Calculate precision and recall.
- Evaluate mean Average Precision (mAP).
- Analyze false positives and false negatives.
- Test on unseen images.

### 3.3 Confidence Threshold Experiment

Compare the following confidence thresholds:

| Experiment | Confidence Threshold |
|---|---:|
| Experiment 1 | 0.25 |
| Experiment 2 | 0.35 |
| Experiment 3 | 0.50 |
| Experiment 4 | 0.65 |

Compare detection quality using ground-truth annotations.

This experiment is planned and has not yet been completed.

### 3.4 Application Improvements

- Add batch image processing.
- Add video object detection.
- Add detection history.
- Add analytics and result summaries.
- Improve the user interface.

### 3.5 Performance Optimization

- Reduce inference time.
- Optimize image preprocessing.
- Monitor memory usage.
- Evaluate deployment on different hardware environments.

### 3.6 Responsible AI

- Evaluate possible dataset bias.
- Use images responsibly and with appropriate permission.
- Inform users that predictions may contain errors.
- Encourage human verification for important decisions.

## 4. Conclusion

The current application demonstrates a complete object detection workflow from image upload to deployed inference.

Future improvements will focus on model evaluation, dataset diversity, robustness, performance optimization, and additional application features.

The project should be considered a successfully demonstrated educational capstone, not a fully production-validated system.