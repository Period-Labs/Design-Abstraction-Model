from __future__ import annotations
from copy import deepcopy
from typing import Any, Callable

from .semantic_visual import evaluate_semantic_overlay
from .visual import build_image_analysis_request, critique_visual_plan


PixelEvaluator = Callable[[dict[str, Any]], dict[str, Any] | None]


def _objects(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {o["id"]: o for o in model.get("objects", []) if o.get("id")}


def apply_text_placement(
    model: dict[str, Any],
    candidate: dict[str, Any],
    *,
    object_id: str = "headline",
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Move one overlay text object into a normalized hero-region candidate.

    v0.1 preserves the authored text footprint. It changes position only; font,
    copy, width, height, and the hero asset remain untouched.
    """
    revised = deepcopy(model)
    objects = _objects(revised)
    obj = objects.get(object_id)
    hero = objects.get("hero") or next(
        (o for o in revised.get("objects", []) if o.get("semantic_role") == "primary-visual"),
        None,
    )
    box = candidate.get("box") or {}
    if not obj or not hero or not box:
        return revised, {"status": "not-applicable", "reason": "missing-object-hero-or-candidate-box"}

    og = obj.get("geometry") or {}
    hg = hero.get("geometry") or {}
    ow, oh = float(og.get("width", 0)), float(og.get("height", 0))
    hx, hy = float(hg.get("x", 0)), float(hg.get("y", 0))
    hw, hh = float(hg.get("width", 0)), float(hg.get("height", 0))
    if min(ow, oh, hw, hh) <= 0:
        return revised, {"status": "not-applicable", "reason": "invalid-geometry"}
    if ow > hw or oh > hh:
        return revised, {"status": "not-applicable", "reason": "text-footprint-larger-than-hero"}

    cx = hx + (float(box.get("x", 0)) + float(box.get("width", 0)) / 2) * hw
    cy = hy + (float(box.get("y", 0)) + float(box.get("height", 0)) / 2) * hh
    requested_x, requested_y = cx - ow / 2, cy - oh / 2
    applied_x = min(max(requested_x, hx), hx + hw - ow)
    applied_y = min(max(requested_y, hy), hy + hh - oh)

    before = {"x": og.get("x"), "y": og.get("y"), "width": og.get("width"), "height": og.get("height")}
    og["x"], og["y"] = round(applied_x, 3), round(applied_y, 3)
    obj.setdefault("revision_provenance", []).append({
        "operation": "evidence-guided-text-placement",
        "source": "pixel-semantic-placement-candidate",
        "candidate": {k: candidate.get(k) for k in ("column", "row", "comparison_score")},
        "before": before,
        "after": {"x": og["x"], "y": og["y"], "width": og.get("width"), "height": og.get("height")},
    })
    return revised, {
        "status": "applied",
        "object": object_id,
        "before": before,
        "after": {"x": og["x"], "y": og["y"], "width": og.get("width"), "height": og.get("height")},
        "candidate_score": candidate.get("comparison_score"),
    }


def _merge_semantic(critique: dict[str, Any], semantic: dict[str, Any] | None) -> dict[str, Any]:
    merged = deepcopy(critique)
    if not semantic:
        return merged
    resolved = set(semantic.get("resolved_axes", []))
    merged["unknowns"] = [u for u in merged.get("unknowns", []) if u.get("type") not in resolved]
    merged.setdefault("observations", []).extend(semantic.get("observations", []))
    merged.setdefault("risks", []).extend(semantic.get("risks", []))
    return merged


def _placement_risk_score(critique: dict[str, Any]) -> float:
    """Local repair utility: lower is better. Not an aesthetic score."""
    weights = {
        "subject-occlusion": 4.0,
        "overlay-legibility": 2.5,
        "overlay-complexity": 1.5,
    }
    score = 0.0
    for risk in critique.get("risks", []):
        score += weights.get(risk.get("type"), 0.0)
        if risk.get("type") == "subject-occlusion":
            score += 2.0 * float(risk.get("occlusion_risk", 0.0))
    return round(score, 4)


def evaluate_text_placement(
    model: dict[str, Any],
    visual_plan: dict[str, Any],
    *,
    semantic_evidence: dict[str, Any] | None = None,
    pixel_evaluator: PixelEvaluator | None = None,
) -> dict[str, Any]:
    request = build_image_analysis_request(model)
    pixel_evidence = pixel_evaluator(model) if pixel_evaluator else None
    critique = critique_visual_plan(visual_plan, pixel_evidence)
    semantic = None
    if semantic_evidence is not None:
        semantic = evaluate_semantic_overlay(semantic_evidence, request.get("overlay_regions", []))
        critique = _merge_semantic(critique, semantic)
    return {
        "request": request,
        "pixel_evidence": pixel_evidence,
        "semantic_analysis": semantic,
        "critique": critique,
        "placement_risk_score": _placement_risk_score(critique),
    }


def repair_text_placement(
    model: dict[str, Any],
    visual_plan: dict[str, Any],
    placement_candidates: dict[str, Any] | None,
    *,
    semantic_evidence: dict[str, Any] | None = None,
    pixel_evaluator: PixelEvaluator | None = None,
    object_id: str = "headline",
    max_trials: int = 4,
) -> dict[str, Any]:
    """Try placement candidates and adopt only an evidence-measured improvement."""
    baseline = evaluate_text_placement(
        model, visual_plan, semantic_evidence=semantic_evidence, pixel_evaluator=pixel_evaluator
    )
    trials = []
    for candidate in (placement_candidates or {}).get("candidates", [])[:max_trials]:
        revised, trace = apply_text_placement(model, candidate, object_id=object_id)
        if trace.get("status") != "applied":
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
    improved = bool(
        winner
        and winner["evaluation"]["placement_risk_score"] < baseline["placement_risk_score"]
    )

    return {
        "operation": "evidence-guided-text-placement-repair",
        "baseline": baseline,
        "trials": trials,
        "winner": winner if improved else None,
        "applied": improved,
        "model": deepcopy(winner["model"]) if improved else deepcopy(model),
        "final_evaluation": winner["evaluation"] if improved else baseline,
        "policy": "change text position only when re-evaluated evidence reduces placement-specific risk; candidate utility breaks ties only",
    }
