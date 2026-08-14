import os
import tempfile

import numpy as np
from PIL import Image


def test_pil_size_unpacked_as_hw():
    """Image.size returns (W, H); verify downstream arrays use (H, W)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "nonsquare.png")
        # Create a non-square image: height=60, width=80
        Image.fromarray(np.zeros((60, 80, 3), dtype=np.uint8)).save(path)

        image = Image.open(path)
        W, H = image.size
        blank = np.zeros((H, W))
        image_np = np.array(image)

        assert image_np.shape[:2] == (H, W)
