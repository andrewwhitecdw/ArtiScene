import ast
import os
import random

import numpy as np
import pytest

SOURCE = "step0_GPT_common_things.py"


def _extract_seed_everything_source():
    with open(SOURCE, "r") as f:
        src = f.read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == "seed_everything":
            lines = src.splitlines()
            return "\n".join(lines[node.lineno - 1 : node.end_lineno])
    raise RuntimeError("seed_everything not found in source")


def _make_torch(cuda_available):
    class _Cudnn:
        deterministic = None
        benchmark = None

    class _Cuda:
        manual_seed_calls = []

        @staticmethod
        def is_available():
            return cuda_available

        @staticmethod
        def manual_seed(seed):
            _Cuda.manual_seed_calls.append(seed)

    class _Torch:
        manual_seed_calls = []

        @staticmethod
        def manual_seed(seed):
            _Torch.manual_seed_calls.append(seed)

        cuda = _Cuda
        backends = type("Backends", (), {"cudnn": _Cudnn})()

    return _Torch


def test_seed_everything_cpu_no_cuda_call(monkeypatch):
    monkeypatch.setenv("PYTHONHASHSEED", "0")
    torch = _make_torch(False)
    ns = {"random": random, "os": os, "np": np, "torch": torch}
    exec(_extract_seed_everything_source(), ns)
    ns["seed_everything"](42)
    assert torch.manual_seed_calls == [42]
    assert torch.cuda.manual_seed_calls == []
