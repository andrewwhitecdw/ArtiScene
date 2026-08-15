import ast
import pathlib


def test_file_writes_use_context_managers():
    src_file = pathlib.Path(__file__).resolve().parent.parent / "step0_GPT_common_things.py"
    src = src_file.read_text()
    tree = ast.parse(src)

    # There must be no bare `f = open(...)` assignments.
    assign_opens = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Assign)
        and isinstance(node.value, ast.Call)
        and isinstance(node.value.func, ast.Name)
        and node.value.func.id == "open"
    ]
    assert not assign_opens

    # All file writes (furnitures, small_objects, time) must use `with open(...)`.
    with_opens = [node for node in ast.walk(tree) if isinstance(node, ast.With) for item in node.items if isinstance(item.context_expr, ast.Call) and isinstance(item.context_expr.func, ast.Name) and item.context_expr.func.id == "open"]
