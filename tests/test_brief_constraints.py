from pathlib import Path

from dam_experiment.brief import interpret_brief
from dam_experiment.engine import load_model
from dam_experiment.generate import _apply_brief_constraints


ROOT = Path(__file__).resolve().parents[1]


def test_brief_constraints_become_preserve_and_evaluation_requirements():
    brief = interpret_brief("ポスター。日時と場所は必ず読めるようにする。")
    fixture = load_model(ROOT / "examples/a4-event-flyer/base.json")
    model = _apply_brief_constraints(brief, fixture)

    preserved = {(c.get("object"), c.get("property")) for c in model["constraints"] if c.get("source") == "creative-brief"}
    assert ("date", "content") in preserved
    assert ("venue", "content") in preserved

    requirements = model.get("evaluation_requirements", [])
    assert any(r.get("type") == "legibility" and "event-date" in r.get("targets", []) for r in requirements)
