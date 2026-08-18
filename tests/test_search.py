import sys
import unittest
from copy import deepcopy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from dam_experiment.engine import load_model
from dam_experiment.search import search_candidates

FIX = Path(__file__).parents[1] / "examples/a4-event-flyer/base.json"


class CandidateSearchTest(unittest.TestCase):
    def setUp(self):
        self.model = load_model(FIX)

    def test_primary_visual_focus_selects_valid_improvement(self):
        result = search_candidates(
            self.model,
            [
                {"operation": "reduce-secondary-prominence", "delta": 0.03},
                {"operation": "increase-primary-visual", "factor": 1.05},
            ],
            objective="primary-visual-focus",
        )
        self.assertIsNotNone(result["winner"])
        self.assertGreaterEqual(
            result["winner"]["score"]["comparison_score"],
            result["baseline"]["comparison_score"],
        )
        self.assertEqual(result["winner"]["score"]["hard_valid"], 1.0)

    def test_search_does_not_mutate_baseline(self):
        original = deepcopy(self.model)
        search_candidates(
            self.model,
            [{"operation": "increase-primary-visual", "factor": 1.05}],
            objective="primary-visual-focus",
        )
        self.assertEqual(self.model, original)

    def test_not_applicable_candidate_is_not_selected(self):
        result = search_candidates(
            self.model,
            [{"operation": "increase-whitespace", "amount": 12}],
            objective="primary-visual-focus",
        )
        self.assertIsNone(result["winner"])
        self.assertEqual(result["selected_model"], self.model)


if __name__ == "__main__":
    unittest.main()
