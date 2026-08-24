import os
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def test_no_hardcoded_absolute_paths():
    target = os.path.join(REPO_ROOT, 'step0_GPT_common_things.py')
    with open(target, 'r', encoding='utf-8') as f:
        source = f.read()
    # Reject hardcoded absolute paths like /home/.../Inpaint-Anything
    assert not re.search(r"/home/[^/]+/Inpaint-Anything", source), \
        "Found hardcoded absolute sys.path in step0_GPT_common_things.py"
    assert "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))" in source
