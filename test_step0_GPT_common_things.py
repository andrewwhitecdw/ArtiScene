import os
import sys
import tempfile
import unittest
from unittest.mock import MagicMock


# Stub out heavy/optional dependencies so the module can be imported in CI.
_MOCKED_MODULES = [
    'torch',
    'numpy',
    'transformers',
    'matplotlib',
    'matplotlib.pyplot',
    'PIL',
    'PIL.Image',
    'cv2',
    'lama_inpaint',
    'utils',
    'segment_anything',
    'openai',
]
for _mod in _MOCKED_MODULES:
    sys.modules[_mod] = MagicMock()

# The module creates an OpenAI client at import time; set a dummy key.
os.environ.setdefault('OPENAI_API_KEY', 'dummy-test-key')

import step0_GPT_common_things as step0


class TestSaveText(unittest.TestCase):
    def test_save_text_writes_and_closes_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, 'test.txt')
            step0._save_text(path, 'hello world')
            with open(path, 'r') as f:
                self.assertEqual(f.read(), 'hello world')

    def test_save_text_overwrites_existing_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, 'test.txt')
            step0._save_text(path, 'first')
            step0._save_text(path, 'second')
            with open(path, 'r') as f:
                self.assertEqual(f.read(), 'second')
