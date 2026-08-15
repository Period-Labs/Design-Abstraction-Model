import sys
import unittest
from copy import deepcopy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from dam_experiment.engine import load_model, validate
from dam_experiment.relations import apply_relations, relation_aware_revision, relation_report, plan_art_direction

FIX = Path(__file__).parents[1] / "examples/a4-event-flyer/base.json"


class DamRelationExperimentTest(unittest.TestCase):
    def setUp(self):
        self.model = load_model(FIX)

    def test_align_left_relation_changes_target_geometry(self):
        m = deepcopy(self.model)
        m["relations"].append({"type": "align-left", "anchor": "headline", "target": "date", "offset": 0})
        revised, actions = apply_relations(m)
        objs = {o["id"]: o for o in revised["objects"]}
        self.assertEqual(objs["date"]["geometry"]["x"], objs["headline"]["geometry"]["x"])
        self.assertEqual(actions[-1]["status"], "applied")

    def test_soft_gap_preference_is_applied(self):
        m = deepcopy(self.model)
        m["relations"].append({"type": "vertical-gap", "above": "headline", "below": "date", "gap": 32, "min_gap": 16})
        revised, record = relation_aware_revision(m)
        report = [r for r in record["relation_validation"] if r["relation"] == "vertical-gap"][-1]
        self.assertTrue(report["hard_satisfied"])
        self.assertTrue(report["soft_satisfied"])
        self.assertEqual(validate(revised), [])

    def test_hard_geometry_lock_blocks_soft_relation_without_mutation(self):
        m = deepcopy(self.model)
        m["constraints"].append({"type": "preserve-property", "object": "date", "property": "geometry", "hard": True})
        m["relations"].append({"type": "align-left", "anchor": "headline", "target": "date"})
        before_x = next(o for o in m["objects"] if o["id"] == "date")["geometry"]["x"]
        revised, actions = apply_relations(m)
        after_x = next(o for o in revised["objects"] if o["id"] == "date")["geometry"]["x"]
        self.assertEqual(before_x, after_x)
        self.assertEqual(actions[-1]["status"], "blocked")

    def test_art_direction_returns_candidates_not_fixed_parameters(self):
        plan = plan_art_direction(self.model, "もう少し上品で親しみやすく")
        self.assertGreaterEqual(len(plan["candidates"]), 3)
        self.assertIn("no universal style-to-parameter mapping", plan["policy"])
        self.assertTrue(all("operation" in c and "confidence" in c for c in plan["candidates"]))


if __name__ == "__main__":
    unittest.main()
