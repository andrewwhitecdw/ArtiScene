import os
import tempfile


def test_category_trailing_newline_is_stripped():
    with tempfile.TemporaryDirectory() as tmpdir:
        category_path = os.path.join(tmpdir, 'category.txt')
        with open(category_path, 'w') as f:
            f.write('style living room\n')

        with open(category_path, 'r') as f:
            scene_category = f.readline().rstrip()
        scene_category = scene_category.split('style ')[-1]

        assert scene_category == 'living room'
