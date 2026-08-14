"""Tests for the LLM comma-list parsing logic used in step0_GPT_common_things.py."""


# Mirrors parse_llm_comma_list in step0_GPT_common_things.py so the test is
# self-contained and does not require heavy optional imports.
def parse_llm_comma_list(reply):
    """Parse a comma-separated list from the LLM, tolerating missing trailing punctuation."""
    return [n.strip().rstrip('.').strip() for n in reply.strip().split(',') if n.strip()]


def test_parse_with_trailing_period():
    assert parse_llm_comma_list("bed, chair, table, lamp.") == [
        "bed",
        "chair",
        "table",
        "lamp",
    ]


def test_parse_without_trailing_period():
    assert parse_llm_comma_list("bed, chair, table, lamp") == [
        "bed",
        "chair",
        "table",
        "lamp",
    ]


def test_parse_with_whitespace_and_empty_items():
    assert parse_llm_comma_list("  bed ,, chair , , table  ") == [
        "bed",
        "chair",
        "table",
    ]


