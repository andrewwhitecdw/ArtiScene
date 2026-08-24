import os

SCRIPT = os.path.join(os.path.dirname(__file__), '..', 'step0_GPT_common_things.py')


def test_no_hardcoded_author_path():
    with open(SCRIPT, 'r', encoding='utf-8') as f:
        source = f.read()
    assert '/home/zg45/Inpaint-Anything' not in source, \
        "Hardcoded author-specific absolute path still present"


def test_portable_path_resolution_present():
    with open(SCRIPT, 'r', encoding='utf-8') as f:
        source = f.read()
    assert 'INPAINT_ANYTHING_PATH' in source, \
        "Environment variable override is missing"
    assert 'os.path.dirname(os.path.abspath(__file__))' in source, \
