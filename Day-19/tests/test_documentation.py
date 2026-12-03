from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "docs/model_card.md",
    "docs/responsible_ai.md",
    "docs/reproducibility.md",
    "reports/robustness_analysis.md",
]


@pytest.mark.parametrize("file_path", REQUIRED_FILES)
def test_documentation_files_exist(file_path):
    """Check that all required documentation files exist."""
    path = PROJECT_ROOT / file_path
    assert path.exists(), f"Missing file: {file_path}"


@pytest.mark.parametrize("file_path", REQUIRED_FILES)
def test_documentation_files_not_empty(file_path):
    """Check that documentation files contain content."""
    path = PROJECT_ROOT / file_path
    assert path.read_text(encoding="utf-8").strip(), (
        f"File is empty: {file_path}"
    )


@pytest.mark.parametrize("file_path", REQUIRED_FILES)
def test_documentation_has_markdown_heading(file_path):
    """Check that each document contains a Markdown heading."""
    path = PROJECT_ROOT / file_path
    content = path.read_text(encoding="utf-8")
    assert any(
        line.strip().startswith("#") for line in content.splitlines()
    ), f"Missing Markdown heading: {file_path}"
