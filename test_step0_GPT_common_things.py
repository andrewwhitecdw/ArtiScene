import unittest
from step0_GPT_common_things import parse_name_list


class TestParseNameList(unittest.TestCase):
    def test_trailing_period(self):
        self.assertEqual(parse_name_list("chair, table, bed."), ["chair", "table", "bed"])

    def test_no_trailing_punctuation(self):
        self.assertEqual(parse_name_list("chair, table, bed"), ["chair", "table", "bed"])

    def test_trailing_exclamation_and_whitespace(self):
        self.assertEqual(parse_name_list("chair, table, bed!  "), ["chair", "table", "bed"])

    def test_no_space_after_comma(self):
        self.assertEqual(parse_name_list("chair,table,bed."), ["chair", "table", "bed"])

    def test_internal_punctuation_preserved(self):
        self.assertEqual(
            parse_name_list("pool table, dining table, women's shoe."),
            ["pool table", "dining table", "women's shoe"],
        )


if __name__ == "__main__":
    unittest.main()
