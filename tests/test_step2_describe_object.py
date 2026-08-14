import ast
import os
import unittest


class TestStep2DescribeObject(unittest.TestCase):
    def test_text_content_blocks_have_no_detail(self):
        """OpenAI chat completion content blocks of type 'text' must not include 'detail'."""
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        source_path = os.path.join(repo_root, "step2_describe_object.py")
        with open(source_path, "r") as f:
            tree = ast.parse(f.read())

        for node in ast.walk(tree):
            if not isinstance(node, ast.Dict):
                continue
            keys = [
                k.value if isinstance(k, ast.Constant) else None for k in node.keys
            ]
            if "type" not in keys or "detail" not in keys:
                continue
            type_idx = keys.index("type")
            type_value = node.values[type_idx]
            if isinstance(type_value, ast.Constant) and type_value.value == "text":
                self.fail(
                    "Found an OpenAI text content block containing an invalid 'detail' key"
                )


