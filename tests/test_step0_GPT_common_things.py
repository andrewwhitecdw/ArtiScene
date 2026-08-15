import os
os.environ.setdefault('OPENAI_API_KEY', 'test-key')

import unittest
from step0_GPT_common_things import parse_gpt_list


class TestParseGptList(unittest.TestCase):
    def test_trailing_period(self):
        self.assertEqual(
            parse_gpt_list('lamp, vase, clock.'),
            ['lamp', 'vase', 'clock'],
        )

    def test_no_trailing_period(self):
        self.assertEqual(
            parse_gpt_list('lamp, vase, clock'),
            ['lamp', 'vase', 'clock'],
        )

    def test_extra_whitespace(self):
        self.assertEqual(
            parse_gpt_list(' lamp , vase ,clock '),
            ['lamp', 'vase', 'clock'],
        )

    def test_empty_entries(self):
        self.assertEqual(
            parse_gpt_list('lamp,, ,vase'),
            ['lamp', 'vase'],
        )

    def test_uppercase_and_period(self):
        self.assertEqual(
            parse_gpt_list('Lamp, Vase.'),
            ['lamp', 'vase'],
        )

    def test_single_item(self):
        self.assertEqual(parse_gpt_list('lamp.'), ['lamp'])


if __name__ == '__main__':
    unittest.main()
