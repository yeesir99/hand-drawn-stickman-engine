import unittest
from stickman_engine.characters import PRESETS
from stickman_engine.exporter import render_svg

class CharacterTests(unittest.TestCase):
    def test_all_presets_render_svg(self):
        self.assertEqual(set(PRESETS), {"soldier", "knight", "police"})
        for name in PRESETS:
            svg = render_svg(name)
            self.assertIn("<svg", svg)
            self.assertIn("</svg>", svg)
            self.assertIn("viewBox=", svg)

    def test_unknown_preset_fails(self):
        with self.assertRaises(ValueError):
            render_svg("astronaut")

if __name__ == "__main__":
    unittest.main()
