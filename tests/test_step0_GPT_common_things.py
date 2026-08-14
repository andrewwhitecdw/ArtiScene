import ast
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "step0_GPT_common_things.py"


def test_all_file_opens_use_context_managers():
    """Regression test: every call to open() in the script must be wrapped in a with statement."""
    tree = ast.parse(SOURCE.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and _is_open_call(node):
            assert _is_with_context_expr(node, tree), (
                f"open() call at line {node.lineno} is not inside a with statement"
            )


def _is_open_call(node: ast.Call) -> bool:
    func = node.func
    return isinstance(func, ast.Name) and func.id == "open"


def _is_with_context_expr(node: ast.Call, tree: ast.AST) -> bool:
    for parent in ast.walk(tree):
        if isinstance(parent, ast.With):
            for item in parent.items:
                if item.context_expr is node:
                    return True
