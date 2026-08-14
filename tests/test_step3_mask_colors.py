import os
import sys
import tempfile
import numpy as np
from PIL import Image
import cv2

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from step3_depth_bbox_pipeline import generate_pointcloud_method4


def test_mask_colors_sized_for_many_masks():
    with tempfile.TemporaryDirectory() as tmpdir:
        rgb_path = os.path.join(tmpdir, 'rgb.png')
        depth_path = os.path.join(tmpdir, 'depth.png')
        out_path = os.path.join(tmpdir, 'out.ply')

        Image.new('RGB', (10, 10), color=(128, 128, 128)).save(rgb_path)
        Image.fromarray(np.full((10, 10), 100, dtype=np.uint8), mode='L').save(depth_path)

        mask_files = []
        masks = []
        for i in range(55):
            mask_path = os.path.join(tmpdir, 'mask_{:03d}.png'.format(i))
            arr = np.zeros((10, 10), dtype=np.uint8)
            for j in range(10):
                arr[j, 0] = 255
            cv2.imwrite(mask_path, arr)
            mask_files.append(mask_path)
            masks.append(arr)

        mask_colors = np.random.randint(0, high=255, size=(len(mask_files), 3))

        generate_pointcloud_method4(
            rgb_path, depth_path, out_path, masks, mask_colors, mask_files, scale=1
        )

        assert os.path.exists(out_path)
        assert os.path.exists(out_path.replace('.ply', '.json'))
