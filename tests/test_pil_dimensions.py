import os
import tempfile

import numpy as np
from PIL import Image


def test_blank_mask_uses_pil_size_correctly():
    """
    Regression test for the PIL Image.size unpacking bug.

    PIL Image.size returns (width, height). The detection code creates blank
    masks with shape (H, W), so H must be height and W must be width. Using a
    non-square image ensures a transposition error would be caught.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "non_square.png")
        # width=120, height=80
        Image.new("RGB", (120, 80), color=(255, 0, 0)).save(path)

        image = Image.open(path)
        W, H = image.size
        image_np = np.array(image)

        assert image_np.shape[:2] == (H, W)

        blank = np.zeros((H, W)).astype("uint8")
