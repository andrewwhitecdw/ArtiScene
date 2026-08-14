import sys
import os

# Make the script directory importable so we can load the helper.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from step0_GPT_common_things import _parse_comma_list


def test_parse_comma_list_with_trailing_period():
    reply = "bed, chair, table."
    assert _parse_comma_list(reply) == ["bed", "chair", "table"]


def test_parse_comma_list_without_trailing_period():
    reply = "bed, chair, table"
    assert _parse_comma_list(reply) == ["bed", "chair", "table"]


def test_parse_comma_list_preserves_last_item_with_no_punctuation():
    # The old reply[:-1] would turn 'sofa' into 'sof' here.
    reply = "bed, chair, sofa"
    assert _parse_comma_list(reply) == ["bed", "chair", "sofa"]
