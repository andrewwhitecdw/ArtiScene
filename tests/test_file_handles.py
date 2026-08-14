import ast
from pathlib import Path


def test_no_bare_open_assignments():
    """Every open() call must be wrapped in a with-statement so handles are closed."""
    src_path = Path(__file__).resolve().parents[1] / "step0_GPT_common_things.py"
    tree = ast.parse(src_path.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            value = node.value
            if isinstance(value, ast.Call) and getattr(value.func, "id", None) == "open":
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        raise AssertionError(
                            f"Bare open() assigned to {target.id!r} at line {node.lineno}; "
                            "wrap it in a with-statement so the handle is closed."
                        )
