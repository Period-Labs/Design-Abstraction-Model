from __future__ import annotations
import json
from copy import deepcopy
from pathlib import Path
from typing import Any

from .critics import critique_pattern
from .engine import load_model
from .knowledge import load_patterns, retrieve_patterns
from .projection import project_pattern
from .rendering import render_svg_layered
from .repair import critic_guided_repair


def _pattern_map(patterns: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {p["id"]: p for p in patterns}


def _apply_brief_constraints(brief: dict[str, Any], fixture: dict[str, Any]) -> dict[str, Any]:
    """Translate supported Creative Brief constraints into DAM constraints/requirements.

    Content preservation is deterministic and can be a hard constraint.
    Legibility is evaluative, so it is recorded as a critic requirement rather
    than pretending the current engine can prove it before rendering.
    """
    model = deepcopy(fixture)
    constraints = model.setdefault("constraints", [])
    requirements = model.setdefault("evaluation_requirements", [])

    role_to_object = {
        o.get("semantic_role"): o.get("id")
        for o in model.get("objects", [])
        if o.get("semantic_role") and o.get("id")
    }

    for item in brief.get("constraints", []):
        ctype = item.get("type")
        if ctype == "preserve-date" and role_to_object.get("event-date"):
            constraints.append({"type": "preserve-property", "object": role_to_object["event-date"], "property": "content", "hard": True, "source": "creative-brief"})
        elif ctype == "preserve-venue" and role_to_object.get("venue"):
            constraints.append({"type": "preserve-property", "object": role_to_object["venue"], "property": "content", "hard": True, "source": "creative-brief"})
        elif ctype == "must-remain-legible":
            requirements.append({"type": "legibility", "targets": ["event-date", "venue"], "source": "creative-brief", "status": "requires-evaluation"})

    model["brief_constraints_applied"] = {
        "source_constraints": brief.get("constraints", []),
        "hard_constraints_added": [c for c in constraints if c.get("source") == "creative-brief"],
        "evaluation_requirements_added": [r for r in requirements if r.get("source") == "creative-brief"],
    }
    return model


def generate_from_brief(
    brief: dict[str, Any],
    fixture: dict[str, Any],
    patterns: list[dict[str, Any]],
    *,
    top_k: int = 3,
    repair: bool = True,
) -> dict[str, Any]:
    """Run the first end-to-end DAM generation pipeline.

    Pipeline:
      brief -> constraint projection -> pattern retrieval -> projection ->
      critique -> optional repair -> SVG

    The function intentionally returns all candidates and traces. Selection is
    not collapsed to one universal aesthetic score.
    """
    constrained_fixture = _apply_brief_constraints(brief, fixture)
    ranked = retrieve_patterns(brief, patterns, top_k=top_k)
    patterns_by_id = _pattern_map(patterns)
    candidates = []

    for rank, match in enumerate(ranked, start=1):
        pattern = patterns_by_id[match["pattern_id"]]
        projected, projection_trace = project_pattern(constrained_fixture, pattern["id"])
        initial_critique = critique_pattern(pattern, projected)

        repair_result = None
        final_model = deepcopy(projected)
        final_critique = initial_critique
        if repair:
            repair_result = critic_guided_repair(pattern, projected)
            final_model = repair_result["model"]
            final_critique = repair_result["after_critique"]

        svg = render_svg_layered(final_model)
        candidates.append({
            "rank": rank,
            "pattern": match,
            "projection": projection_trace,
            "initial_critique": initial_critique,
            "repair": repair_result,
            "final_critique": final_critique,
            "model": final_model,
            "svg": svg,
        })

    return {
        "brief": brief,
        "constraint_projection": constrained_fixture.get("brief_constraints_applied", {}),
        "candidates": candidates,
        "policy": {
            "retrieval": "contextual-fit ranking only",
            "constraints": "deterministic preservation becomes hard DAM constraints; perceptual requirements remain critic obligations",
            "critique": "pattern-specific diagnostics",
            "repair": "observed and explainable failures only",
            "selection": "no universal aesthetic score; retain candidate set and evidence",
        },
    }


def write_generation(result: dict[str, Any], output_dir: str | Path) -> dict[str, Any]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    summary = {
        "brief": result["brief"],
        "constraint_projection": result.get("constraint_projection", {}),
        "policy": result["policy"],
        "candidates": [],
    }

    for c in result["candidates"]:
        pid = c["pattern"]["pattern_id"]
        filename = f'{c["rank"]}-{pid}.svg'
        (out / filename).write_text(c["svg"], encoding="utf-8")
        summary["candidates"].append({
            "rank": c["rank"],
            "pattern": c["pattern"],
            "projection": c["projection"],
            "initial_critique": c["initial_critique"],
            "repairs": c["repair"]["repairs"] if c["repair"] else [],
            "unresolved_unknowns": c["repair"]["unresolved_unknowns"] if c["repair"] else [],
            "final_critique": c["final_critique"],
            "file": filename,
        })

    (out / "result.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def generate_from_files(
    brief_path: str | Path,
    fixture_path: str | Path,
    patterns_dir: str | Path,
    output_dir: str | Path,
    *,
    top_k: int = 3,
    repair: bool = True,
) -> dict[str, Any]:
    brief = json.loads(Path(brief_path).read_text(encoding="utf-8"))
    fixture = load_model(fixture_path)
    patterns = load_patterns(patterns_dir)
    result = generate_from_brief(brief, fixture, patterns, top_k=top_k, repair=repair)
    return write_generation(result, output_dir)
