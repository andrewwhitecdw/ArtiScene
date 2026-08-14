import argparse


# Replicate the conversion helper used in step1_first_detect_together.py
def str2bool(v):
    if isinstance(v, bool):
        return v
    if v.strip().lower() in ('yes', 'true', 't', 'y', '1'):
        return True
    if v.strip().lower() in ('no', 'false', 'f', 'n', '0'):
        return False
    raise argparse.ArgumentTypeError(f"Invalid boolean value: {v!r}")


def test_str2bool():
    assert str2bool('False') is False
    assert str2bool('false') is False
    assert str2bool('FALSE') is False
    assert str2bool('0') is False
    assert str2bool('no') is False
    assert str2bool('True') is True
    assert str2bool('true') is True
    assert str2bool('1') is True
    assert str2bool('yes') is True
    assert str2bool(True) is True
    assert str2bool(False) is False


def test_inpaint_argparse():
    parser = argparse.ArgumentParser()
    parser.add_argument('--inpaint', type=str2bool, default=True)
    assert parser.parse_args([]).inpaint is True
    assert parser.parse_args(['--inpaint', 'False']).inpaint is False
