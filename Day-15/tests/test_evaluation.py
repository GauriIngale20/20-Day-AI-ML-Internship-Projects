from src.threshold_analyzer import calculate_iou
from src.evaluator import load_config


def test_iou_identical_boxes():
    box = [0, 0, 100, 100]
    assert calculate_iou(box, box) == 1.0


def test_iou_no_overlap():
    box_a = [0, 0, 10, 10]
    box_b = [20, 20, 30, 30]
    assert calculate_iou(box_a, box_b) == 0.0


def test_iou_partial_overlap():
    box_a = [0, 0, 10, 10]
    box_b = [5, 5, 15, 15]
    assert round(calculate_iou(box_a, box_b), 2) == 0.14


def test_config_thresholds():
    config = load_config()
    assert config["confidence_thresholds"] == [0.10, 0.25, 0.50, 0.75]


def test_config_model_path_exists():
    from src.evaluator import resolve_path
    config = load_config()
    assert resolve_path(config["model"]).exists()
