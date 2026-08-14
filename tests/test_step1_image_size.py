import os
import tempfile
import unittest
import numpy as np
from PIL import Image

class TestImageSizeUnpacking(unittest.TestCase):
    def test_non_square_mask_shape(self):
        """Verify the mask canvas matches the image orientation."""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, 'non_square.png')
            arr = np.random.randint(0, 255, (30, 40, 3), dtype=np.uint8)
            Image.fromarray(arr).save(path)

            image = Image.open(path)
            W, H = image.size
            self.assertEqual((W, H), (40, 30))
            self.assertEqual(np.array(image).shape[:2], (H, W))

            blank = np.zeros((H, W))
            self.assertEqual(blank.shape, (H, W))

            # Guard against the old transposition bug (H,W=image.size)
            bad_H, bad_W = image.size
            bad_blank = np.zeros((bad_H, bad_W))
            self.assertNotEqual(bad_blank.shape, np.array(image).shape[:2])

if __name__ == '__main__':
