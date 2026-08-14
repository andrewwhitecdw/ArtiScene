import argparse
import unittest


def _str_to_bool(value):
    if isinstance(value, bool):
        return value
    return value.lower() in ('true', '1', 't', 'yes', 'y')


class TestInpaintArgparse(unittest.TestCase):
    def test_inpaint_flag_can_be_disabled(self):
        parser = argparse.ArgumentParser()
        parser.add_argument('--inpaint', type=_str_to_bool, default=True)
        self.assertFalse(parser.parse_args(['--inpaint', 'False']).inpaint)
        self.assertFalse(parser.parse_args(['--inpaint', 'false']).inpaint)
        self.assertFalse(parser.parse_args(['--inpaint', '0']).inpaint)
        self.assertTrue(parser.parse_args([]).inpaint)
