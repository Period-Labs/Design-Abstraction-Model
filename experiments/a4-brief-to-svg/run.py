from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from dam_experiment.engine import load_model
from dam_experiment.knowledge import load_patterns, retrieve_patterns
from dam_experiment.projection import project_pattern
from dam_experiment.rendering import render_svg_layered

HERE = Path(__file__).parent
OUT = HERE / "outputs"
OUT.mkdir(exist_ok=True)

briefs = json.loads((HERE / "briefs.json").read_text(encoding="utf-8"))
patterns = load_patterns(ROOT / "knowledge" / "patterns")
fixture = load_model(HERE / "fixture.json")
results = {}

for brief_id, brief in briefs.items():
    ranked = retrieve_patterns(brief, patterns, top_k=3)
    generated = []
    for rank, match in enumerate(ranked, start=1):
        projected, trace = project_pattern(fixture, match["pattern_id"])
        filename = f"{brief_id}-{rank}-{match['pattern_id']}.svg"
        (OUT / filename).write_text(render_svg_layered(projected), encoding="utf-8")
        generated.append({"rank": rank, "pattern": match, "projection": trace, "file": filename})
    results[brief_id] = generated

(HERE / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(results, ensure_ascii=False, indent=2))
