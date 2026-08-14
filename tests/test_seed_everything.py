import sys
sys.path.insert(0, '.')

from step2_describe_object import seed_everything
import torch

def test_seed_everything_cudnn_flags():
    """seed_everything must disable cudnn.benchmark to preserve determinism."""
    seed_everything(42)
    assert torch.backends.cudnn.deterministic is True
    assert torch.backends.cudnn.benchmark is False
