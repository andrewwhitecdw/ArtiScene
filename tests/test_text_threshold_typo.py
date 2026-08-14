import ast
import pathlib


ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "step1_first_detect_together.py"


def test_app_fn_uses_text_threshold():
    src = SOURCE.read_text(encoding="utf-8")
    assert "text_threhsold" not in src, "misspelled text_threhsold still present in source"
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "app_fn":
            arg_names = [arg.arg for arg in node.args.args]
            assert "text_threshold" in arg_names, "app_fn should accept text_threshold"
            assert "text_threhsold" not in arg_names, "app_fn should not accept text_threhsold"
            return
