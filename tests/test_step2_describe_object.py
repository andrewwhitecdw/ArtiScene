import re
from pathlib import Path

SCRIPT = Path(__file__).parent.parent / "step2_describe_object.py"


def test_base_image_encoded_once():
    source = SCRIPT.read_text()
    loop_start = source.find("for segment_file in segment_files:")
    assert loop_start != -1
    loop_body = source[loop_start:]
    loop_end = loop_body.find("filtered_results = process_json_dict(results)")
    assert loop_end != -1
    loop_body = loop_body[:loop_end]
    # The base image must not be re-encoded inside the per-segment loop.
    assert "encode_image(args.image_path)" not in loop_body
    # It should still be encoded exactly once before the loop.
    assert source.count("encode_image(args.image_path)") == 1
