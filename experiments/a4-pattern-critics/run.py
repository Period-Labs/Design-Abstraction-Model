from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from dam_experiment.critics import critique_pattern
from dam_experiment.engine import load_model
from dam_experiment.knowledge import load_patterns
from dam_experiment.projection import project_pattern

SOURCE = ROOT / "experiments" / "a4-brief-to-svg"
fixture = load_model(SOURCE / "fixture.json")
patterns = load_patterns(ROOT / "knowledge" / "patterns")

results = {}
for pattern in patterns:
    projected, trace = project_pattern(fixture, pattern["id"])
    if trace["status"] != "applied":
        continue
    results[pattern["id"]] = critique_pattern(pattern, projected)

out = Path(__file__).parent / "results.json"
out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(results, ensure_ascii=False, indent=2))
