import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from dam_experiment.typography import HeuristicMetricsProvider, TextMetrics, text_layout, wrap_with_metrics


class NarrowProvider:
    def measure(self, text, *, font_family, font_size, weight=400):
        return TextMetrics(width=len(text) * 10, ascent=8, descent=2, line_height=12)


class WideProvider:
    def measure(self, text, *, font_family, font_size, weight=400):
        return TextMetrics(width=len(text) * 30, ascent=8, descent=2, line_height=12)


class TypographyExperimentTest(unittest.TestCase):
    def test_metrics_provider_changes_wrapping(self):
        text = "ABCDEFGH"
        narrow = wrap_with_metrics(text, 50, font_family="x", font_size=10, weight=400, provider=NarrowProvider())
        wide = wrap_with_metrics(text, 50, font_family="x", font_size=10, weight=400, provider=WideProvider())
        self.assertLess(len(narrow), len(wide))

    def test_derived_layout_does_not_mutate_authored_geometry(self):
        obj = {
            "type": "text",
            "content": "真夏のクラフトビールフェスティバル",
            "geometry": {"width": 200, "height": 100},
            "typography": {"font_family": "sans-serif", "font_size": 32, "line_height": 1.2, "weight": 700},
        }
        before_height = obj["geometry"]["height"]
        derived = text_layout(obj, HeuristicMetricsProvider())
        self.assertEqual(obj["geometry"]["height"], before_height)
        self.assertGreaterEqual(derived["line_count"], 2)
        self.assertIn("metrics_provider", derived)


if __name__ == "__main__":
    unittest.main()
