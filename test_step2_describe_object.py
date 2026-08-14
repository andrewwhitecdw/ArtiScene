import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
os.environ.setdefault('OPENAI_API_KEY', 'test-key')

from step2_describe_object import template_rotate4


def test_scene_description_variable_is_rendered():
    theme = "a cozy modern living room"
    rendered = template_rotate4.render(scene_description=theme)
    assert theme in rendered
