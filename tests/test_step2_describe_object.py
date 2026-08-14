import unittest
from step2_describe_object import template_rotate4


class TestTemplateRender(unittest.TestCase):
    def test_scene_description_placeholder(self):
        desc = "a modern industrial loft"
        prompt = template_rotate4.render(scene_description=desc)
        self.assertIn(desc, prompt)
        self.assertNotIn("{{scene_description}}", prompt)
        self.assertNotIn("{{scene}}", prompt)

