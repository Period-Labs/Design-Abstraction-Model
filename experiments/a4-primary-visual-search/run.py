from itertools import combinations
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "src"))

from dam_experiment.engine import render_svg
from dam_experiment.search import apply_operations

fixture = json.loads((HERE / "fixture.json").read_text(encoding="utf-8"))
operations = [
    ("A-scale-hero", {"operation": "increase-primary-visual", "factor": 1.05}),
    ("B-deemphasize-secondary", {"operation": "reduce-secondary-prominence", "delta": 0.08}),
    ("C-increase-whitespace", {"operation": "increase-whitespace", "amount": 12}),
]

out = HERE / "outputs"
out.mkdir(exist_ok=True)

variants = [("baseline", fixture)]
for depth in range(1, len(operations) + 1):
    for combo in combinations(operations, depth):
        label = "_".join(name for name, _ in combo)
        model, _traces = apply_operations(fixture, [op for _, op in combo])
        variants.append((label, model))

for label, model in variants:
    (out / f"{label}.svg").write_text(render_svg(model), encoding="utf-8")

cards = "".join(
    f'<div class="card"><h2>{label}</h2><img src="outputs/{label}.svg"></div>'
    for label, _ in variants
)
html = f"""<!doctype html><meta charset="utf-8"><title>DAM experiment</title>
<style>
body{{font-family:sans-serif;background:#eee;margin:24px}}
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}}
.card{{background:white;padding:12px}}
img{{width:100%;border:1px solid #ccc}}
</style>
<h1>A4 Primary Visual Search</h1><div class="grid">{cards}</div>"""
(HERE / "index.html").write_text(html, encoding="utf-8")
print(f"generated {len(variants)} variants")