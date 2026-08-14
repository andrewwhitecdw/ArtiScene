import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SOURCE = os.path.join(ROOT, 'step1_first_detect_together.py')

def test_furniture_cache_uses_consistent_filename():
    """Regression test for the furniture cache filename mismatch.

    The existence check, read path and write path must all use the same
    filename pattern so the cache is reused after it is written.
    """
    assert os.path.exists(SOURCE), f"Source file not found: {SOURCE}"
    source = open(SOURCE, 'r').read()

    exist_match = re.search(
        r"if '([^']+)'\+suffix\+'\.txt' in os\.listdir\(save_dir\):",
        source,
    )
    assert exist_match, "Could not find furniture cache existence check"
    exist_pattern = exist_match.group(1)

    read_match = re.search(
        r"f=open\(os\.path\.join\(save_dir, '([^']+)'\+suffix\+'\.txt'\), 'r'\)\s*"
        r"extra_furnitures=f\.readline\(\)",
        source,
    )
    assert read_match, "Could not find furniture cache read block"
    read_pattern = read_match.group(1)

    write_match = re.search(
        r"f=open\(os\.path\.join\(save_dir, '([^']+)'\+suffix\+'\.txt'\), 'w'\)\s*"
        r"f\.write\(extra_furnitures\)",
        source,
    )
    assert write_match, "Could not find furniture cache write block"
    write_pattern = write_match.group(1)

    assert exist_pattern == read_pattern == write_pattern, (
        f"Furniture cache filename mismatch: "
        f"existence={exist_pattern!r}, read={read_pattern!r}, write={write_pattern!r}"
    )
