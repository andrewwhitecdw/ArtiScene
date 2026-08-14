import numpy as np
from PIL import Image

def test_image_size_unpacking_matches_numpy_shape():
    # Use a non-square, tall image to ensure H and W are not accidentally swapped.
    true_w = 100
    true_h = 200
    img = Image.new("RGB", (true_w, true_h))

    # This is exactly the unpacking pattern used in step1_first_detect_together.py.
    W, H = img.size

    assert (W, H) == (true_w, true_h), "PIL size must unpack to (width, height)"

    image_np = np.array(img)
    assert image_np.shape[:2] == (H, W), "numpy height/width must match unpacked H, W"

    # Ensure the blank mask shape is not transposed.
    blank = np.zeros((H, W)).astype("uint8")
