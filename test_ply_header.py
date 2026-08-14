import os
import tempfile

import cv2
import numpy as np
from PIL import Image

from step3_depth_bbox_pipeline import generate_pointcloud_method4


def test_ply_header_no_leading_whitespace():
    with tempfile.TemporaryDirectory() as tmpdir:
        rgb_path = os.path.join(tmpdir, "rgb.png")
        depth_path = os.path.join(tmpdir, "depth.png")
        ply_path = os.path.join(tmpdir, "out.ply")

        # 16x16 RGB image
        rgb = Image.fromarray(np.full((16, 16, 3), [255, 0, 0], dtype=np.uint8))
        rgb.save(rgb_path)

        # Depth value 200 -> Z = 20 with z_scale=10
        depth = Image.fromarray(np.full((16, 16), 200, dtype=np.uint8), mode="L")
        depth.save(depth_path)

        # Mask covering a central block of pixels (>10 points for NearestNeighbors)
        mask = np.zeros((16, 16), dtype=np.uint8)
        mask[2:14, 2:14] = 255
        masks = [mask]
        mask_colors = np.array([[0, 255, 0]], dtype=np.uint8)
        mask_files = ["mask.png"]

        generate_pointcloud_method4(
            rgb_path, depth_path, ply_path, masks, mask_colors, mask_files, z_scale=10
        )

        with open(ply_path) as f:
            for line in f:
                line = line.rstrip("\n")
                if line == "end_header":
                    break
                assert not line.startswith(" "), f"PLY header line has leading whitespace: {line!r}"

