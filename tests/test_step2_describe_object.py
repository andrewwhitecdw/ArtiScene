import ast
import pathlib

SOURCE_FILE = pathlib.Path(__file__).resolve().parent.parent / "step2_describe_object.py"


def test_text_blocks_do_not_contain_detail_key():
    """The OpenAI API rejects 'detail' inside plain text content blocks."""
    source = SOURCE_FILE.read_text(encoding="utf-8")
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Dict):
            continue
        keys = [k.value for k in node.keys if isinstance(k, ast.Constant)]
        if "type" not in keys:
            continue
        type_idx = keys.index("type")
        type_value = node.values[type_idx]
        if not (isinstance(type_value, ast.Constant) and type_value.value == "text"):
            continue
        assert "detail" not in keys, (
            "A text content block contains an invalid 'detail' key"
