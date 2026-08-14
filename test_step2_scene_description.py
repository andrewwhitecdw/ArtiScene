import sys
sys.path.insert(0, '.')

from step2_describe_object import template_rotate4

def test_scene_description_substituted():
    rendered = template_rotate4.render(scene_description="sunny modern office")
    assert "sunny modern office" in rendered
    assert "{{" not in rendered
