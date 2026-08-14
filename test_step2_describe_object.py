"""Regression tests for step2_describe_object template rendering."""

from step2_describe_object import template_rotate4


def test_template_rotate4_scene_description_variable():
    """template_rotate4 should render using the scene_description variable."""
    scene = "a cozy bedroom"
    rendered = template_rotate4.render(scene_description=scene)
    assert scene in rendered
