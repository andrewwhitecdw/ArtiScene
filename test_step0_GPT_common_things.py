import ast
import os
import unittest


class ParentVisitor(ast.NodeVisitor):
    def __init__(self):
        self.parents = {}

    def visit(self, node):
        for child in ast.iter_child_nodes(node):
            self.parents[child] = node
            self.visit(child)


class TestOutputFilesClosed(unittest.TestCase):
    def test_all_write_opens_use_context_manager(self):
        source_path = os.path.join(os.path.dirname(__file__), "step0_GPT_common_things.py")
        with open(source_path, "r", encoding="utf-8") as source_file:
            tree = ast.parse(source_file.read())

        visitor = ParentVisitor()
        visitor.visit(tree)

        write_opens = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            if not isinstance(node.func, ast.Name) or node.func.id != "open":
                continue
            mode = None
            if len(node.args) >= 2 and isinstance(node.args[1], ast.Constant):
                mode = node.args[1].value
            for kw in node.keywords:
                if kw.arg == "mode" and isinstance(kw.value, ast.Constant):
                    mode = kw.value.value
            if isinstance(mode, str) and "w" in mode:
                write_opens.append(node)

        self.assertTrue(write_opens, "Expected at least one open() call with write mode")

        for call in write_opens:
            parent = visitor.parents.get(call)
            self.assertIsInstance(
                parent,
                ast.With,
                "Every open() call with write mode must be wrapped in a `with` statement "
                "so the file is closed automatically.",
