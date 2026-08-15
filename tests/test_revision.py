import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from dam_experiment.engine import *

FIX = Path(__file__).parents[1] / "examples/a4-event-flyer/base.json"


class DamExperimentTest(unittest.TestCase):
    def setUp(self):
        self.model = load_model(FIX)

    def test_copy_change_reflows_without_changing_other_content(self):
        revised, diff = revise_copy(self.model, "headline", "真夏のクラフトビールフェスティバル")
        objs = {o["id"]: o for o in revised["objects"]}
        original = {o["id"]: o for o in self.model["objects"]}
        self.assertGreaterEqual(objs["headline"]["_derived"]["line_count"], 2)
        self.assertEqual(objs["body"]["content"], original["body"]["content"])
        self.assertGreater(objs["date"]["geometry"]["y"], 215)
        self.assertEqual(validate(revised), [])
        self.assertTrue(any(c.get("object") == "headline" and c.get("property") == "content" for c in diff["changes"]))

    def test_prominence_preserves_asset_and_copy(self):
        revised, diff = increase_visual_prominence(self.model, "hero", 1.08)
        before = {o["id"]: o for o in self.model["objects"]}
        after = {o["id"]: o for o in revised["objects"]}
        self.assertEqual(before["hero"]["asset"], after["hero"]["asset"])
        self.assertGreater(after["hero"]["geometry"]["width"], before["hero"]["geometry"]["width"])
        self.assertTrue(diff["preserve_assertions"]["asset"])
        self.assertEqual(validate(revised), [])

    def test_svg_renders(self):
        svg = render_svg(self.model)
        self.assertIn("<svg", svg)
        self.assertIn("夏のビール祭り", svg)


if __name__ == "__main__":
    unittest.main()
