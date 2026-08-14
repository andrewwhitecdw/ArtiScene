import pathlib
import re

import pytest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]

def test_only_one_opencv_variant():
    req_file = REPO_ROOT / "requirements.txt"
    assert req_file.exists()
    content = req_file.read_text()
    opencv_lines = [line for line in content.splitlines() if re.match(r"^opencv-python", line)]
    assert len(opencv_lines) == 1, f"Expected exactly one opencv package, found: {opencv_lines}"
