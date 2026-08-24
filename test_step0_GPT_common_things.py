import unittest
from step0_GPT_common_things import parse_comma_list


class TestParseCommaList(unittest.TestCase):
    def test_no_trailing_punctuation(self):
        reply = "cup, glass, bottle"
        self.assertEqual(parse_comma_list(reply), ["cup", "glass", "bottle"])

    def test_trailing_period(self):
        reply = "chair, table, bed."
        self.assertEqual(parse_comma_list(reply), ["chair", "table", "bed"])

    def test_trailing_whitespace_and_newline(self):
        reply = "lamp, rug, pillow\n"
        self.assertEqual(parse_comma_list(reply), ["lamp", "rug", "pillow"])

    def test_extra_spaces_around_commas(self):
        reply = "sofa ,  desk , shelf"
        self.assertEqual(parse_comma_list(reply), ["sofa", "desk", "shelf"])

    def test_empty_and_punctuated_items(self):
        reply = "vase, , bowl, ,"
        self.assertEqual(parse_comma_list(reply), ["vase", "bowl"])

    def test_various_trailing_punctuation(self):
        reply = "tv, radio, clock;"
        self.assertEqual(parse_comma_list(reply), ["tv", "radio", "clock"])


if __name__ == "__main__":
