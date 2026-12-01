from src.config import load_config
from src.model_utils import validate_model, validate_dataset


def test_config_loads_successfully():
    config = load_config()

    assert isinstance(config, dict)
    assert config["epochs"] == 3
    assert config["imgsz"] == 640
    assert config["batch"] == 2


def test_model_exists():
    config = load_config()

    assert validate_model(config["model"]) is True


def test_dataset_exists():
    config = load_config()

    assert validate_dataset(config["data"]) is True
