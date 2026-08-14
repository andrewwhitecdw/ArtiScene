import sys
sys.path.insert(0, '.')
import step0_GPT_common_things as step0

def test_seed_everything_cpu():
    # Should not raise on CPU-only machines
    step0.seed_everything(42)

if __name__ == '__main__':
