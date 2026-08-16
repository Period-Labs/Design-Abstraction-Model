from __future__ import annotations
from copy import deepcopy
from typing import Any, Callable

from .placement_repair import evaluate_text_placement


PixelEvaluator = Callable[[dict[str, Any]], dict[str, Any] | None]


def _objects(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {o["id"]: o for o in model.get("objects", []) if o.get("id")}


def _group_bounds(objects: dict[str, dict[str, Any]], object_ids: list[str]) -> dict[str, float] | None:
    members = []
    for oid in object_ids:
        obj = objects.get(oid)
        g = (obj or {}).get("geometry") or {}
        if not obj or any(k not in g for k in ("x", "y", "width", "height")):
            return None
        members.append(g)
    if not members:
        return None
    left = min(float(g["x"]) for g in members)
    top = min(float(g["y"]) for g in members)
    right = max(float(g["x"]) + float(g["width"]) for g in members)
    bottom = max(float(g["y"]) + float(g["height"]) for g in members)
    return {"x": left, "y": top, "width": right - left, "height": bottom - top}


def _group_invariants(objects: dict[str, dict[str, Any]], object_ids: list[str]) -> dict[str, Any]:
    if len(object_ids) < 2:
        return {"relative_offsets": {}, "reading_order": object_ids}
    anchor = objects[object_ids[0]]["geometry"]
    offsets = {}
    for oid in object_ids[1:]:
        g = objects[oid]["geometry"]
        offsets[oid] = {
            "dx": round(float(g["x"]) - float(anchor["x"]), 6),
            "dy": round(float(g["y"]) - float(anchor["y"]), 6),
        }
    return {"relative_offsets": offsets, "reading_order": list(object_ids)}


def apply_overlay_group_placement(
    model: dict[str, Any],
    candidate: dict[str, Any],
    *,
    object_ids: list[str] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Translate an overlay group while preserving internal composition.

    Only x/y positions change. Relative offsets, footprints, typography, content,
    hierarchy attributes, and the hero asset remain unchanged.
    """
    ids = object_ids or ["headline", "date"]
    revised = deepcopy(model)
    objects = _objects(revised)
    hero = objects.get("hero") or next(
        (o for o in revised.get("objects", []) if o.get("semantic_role") == "primary-visual"),
        None,
    )
    box = candidate.get("box") or {}
    bounds = _group_bounds(objects, ids)
    if not hero or not box or not bounds:
        return revised, {"status": "not-applicable", "reason": "missing-group-hero-or-candidate-box"}

    hg = hero.get("geometry") or {}
    hx, hy = float(hg.get("x", 0)), float(hg.get("y", 0))
    hw, hh = float(hg.get("width", 0)), float(hg.get("height", 0))
    gw, gh = float(bounds["width"]), float(bounds["height"])
    if min(hw, hh, gw, gh) <= 0:
        return revised, {"status": "not-applicable", "reason": "invalid-geometry"}
    if gw > hw or gh > hh:
        return revised, {"status": "not-applicable", "reason": "group-footprint-larger-than-hero"}

    before_invariants = _group_invariants(objects, ids)
    before_positions = {oid: {k: objects[oid]["geometry"][k] for k in ("x", "y", "width", "height")} for oid in ids}

    cx = hx + (float(box.get("x", 0)) + float(box.get("width", 0)) / 2) * hw
    cy = hy + (float(box.get("y", 0)) + float(box.get("height", 0)) / 2) * hh
    requested_x, requested_y = cx - gw / 2, cy - gh / 2
    applied_x = min(max(requested_x, hx), hx + hw - gw)
    applied_y = min(max(requested_y, hy), hy + hh - gh)
    dx, dy = applied_x - float(bounds["x"]), applied_y - float(bounds["y"])

    for oid in ids:
        g = objects[oid]["geometry"]
        g["x"] = round(float(g["x"]) + dx, 3)
        g["y"] = round(float(g["y"]) + dy, 3)
        objects[oid].setdefault("revision_provenance", []).append({
            "operation": "evidence-guided-overlay-group-placement",
            "group": ids,
            "candidate": {k: candidate.get(k) for k in ("column", "row", "comparison_score")},
        })

    after_invariants = _group_invariants(objects, ids)
    return revised, {
        "status": "applied",
        "objects": ids,
        "translation": {"dx": round(dx, 3), "dy": round(dy, 3)},
        "before": before_positions,
        "after": {oid: {k: objects[oid]["geometry"][k] for k in ("x", "y", "width", "height")} for oid in ids},
        "invariants": {
            "before": before_invariants,
            "after": after_invariants,
            "relative_offsets_preserved": before_invariants["relative_offsets"] == after_invariants["relative_offsets"],
            "reading_order_preserved": before_invariants["reading_order"] == after_invariants["reading_order"],
        },
        "candidate_score": candidate.get("comparison_score"),
    }


def repair_overlay_group_placement(
    model: dict[str, Any],
    visual_plan: dict[str, Any],
    placement_candidates: dict[str, Any] | None,
    *,
    semantic_evidence: dict[str, Any] | None = None,
    pixel_evaluator: PixelEvaluator | None = None,
    object_ids: list[str] | None = None,
    max_trials: int = 4,
) -> dict[str, Any]:
    """Try whole-group translations and adopt only a measured improvement."""
    ids = object_ids or ["headline", "date"]
    baseline = evaluate_text_placement(
        model, visual_plan, semantic_evidence=semantic_evidence, pixel_evaluator=pixel_evaluator
    )
    trials = []
    for candidate in (placement_candidates or {}).get("candidates", [])[:max_trials]:
        revised, trace = apply_overlay_group_placement(model, candidate, object_ids=ids)
        if trace.get("status") != "applied" or not trace.get("invariants", {}).get("relative_offsets_preserved"):
            trials.append({"candidate": candidate, "trace": trace, "accepted_for_comparison": False})
            continue
        evaluation = evaluate_text_placement(
            revised, visual_plan, semantic_evidence=semantic_evidence, pixel_evaluator=pixel_evaluator
        )
        trials.append({
            "candidate": candidate,
            "trace": trace,
            "evaluation": evaluation,
            "model": revised,
            "accepted_for_comparison": True,
        })

    comparable = [t for t in trials if t.get("accepted_for_comparison")]
    comparable.sort(key=lambda t: (
        t["evaluation"]["placement_risk_score"],
        -float(t["candidate"].get("comparison_score", 0.0)),
    ))
    winner = comparable[0] if comparable else None
    improved = bool(winner and winner["evaluation"]["placement_risk_score"] < baseline["placement_risk_score"])
    return {
        "operation": "evidence-guided-overlay-group-placement-repair",
        "objects": ids,
        "baseline": baseline,
        "trials": trials,
        "winner": winner if improved else None,
        "applied": improved,
        "model": deepcopy(winner["model"]) if improved else deepcopy(model),
        "final_evaluation": winner["evaluation"] if improved else baseline,
        "policy": "translate an authored overlay group only when evidence lowers placement risk while preserving internal composition",
    }
