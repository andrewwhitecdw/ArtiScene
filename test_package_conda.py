from pathlib import Path

ENV_FILE = Path(__file__).resolve().parent / "package_conda.txt"

def test_no_opencv_python_conflict():
    packages = [
        line.split("=")[0]
        for line in ENV_FILE.read_text().splitlines()
        if line.strip() and not line.startswith("#")
    ]
    assert "opencv-python" not in packages, (
        "opencv-python must be removed because it conflicts with opencv-python-headless"
    )
    assert "opencv-python-headless" in packages, (
        "opencv-python-headless should remain in the exported environment"
    )
