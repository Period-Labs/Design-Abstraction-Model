from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from dam_experiment.engine import load_model
from dam_experiment.knowledge import load_patterns
from dam_experiment.selection import select_pattern_after_projection

SOURCE = ROOT / "experiments" / "a4-brief-to-svg"
briefs = json.loads((SOURCE / "briefs.json").read_text(encoding="utf-8"))
fixture = load_model(SOURCE / "fixture.json")
patterns = load_patterns(ROOT / "knowledge" / "patterns")

results = {}
for brief_id, brief in briefs.items():
    selected = select_pattern_after_projection(brief, patterns, fixture, top_k=3)
    results[brief_id] = {
        "winner": selected["winner"]["evaluation"] if selected["winner"] else None,
        "candidates": [c["evaluation"] for c in selected["candidates"]],
    }

out = Path(__file__).parent / "results.json"
out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(results, ensure_ascii=False, indent=2))
