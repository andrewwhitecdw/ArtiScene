import ast
import pathlib
import pytest

SOURCE = pathlib.Path(__file__).resolve().parents[1] / "step2_describe_object.py"


def test_no_detail_key_in_text_messages():
    """Ensure no content item of type 'text' contains an invalid 'detail' key."""
    tree = ast.parse(SOURCE.read_text())

    for node in ast.walk(tree):
        if not isinstance(node, ast.Dict):
            continue
        keys = [k.value if isinstance(k, ast.Constant) else None for k in node.keys]
        values = node.values

        if "type" not in keys:
            continue

        type_idx = keys.index("type")
        type_value = values[type_idx]
        if isinstance(type_value, ast.Constant) and type_value.value == "text":
            assert "detail" not in keys, (
                "Invalid 'detail' key found inside a text message content item"
