from __future__ import annotations
from typing import Any

from .derived import derive_visual_state
from .engine import validate
from .knowledge import retrieve_patterns
from .projection import project_pattern


def evaluate_projected_candidate(brief: dict[str, Any], retrieval: dict[str, Any], projected: dict[str, Any]) -> dict[str, Any]:
    """Evaluate a projected candidate against the current brief.

    This is an experimental local utility used only for candidate comparison.
    It is not a universal design quality score.
    """
    derived = derive_visual_state(projected)
    hard_valid = 1.0 if not validate(projected) else 0.0
    intents = set(brief.get("intent", []))

    visual_focus = min(1.0, derived["hero_area_ratio"] * 1.7)
    integration = min(1.0, max(derived["headline_over_primary_visual"], derived["date_over_primary_visual"]))
    collision_penalty = min(1.0, derived["text_collision_count"] * 0.25)

    if "increase-primary-visual-focus" in intents or "increase-first-impression-impact" in intents:
        intent_fit = 0.58 * visual_focus + 0.42 * integration
    elif "communicate-information-clearly" in intents or "support-reading-order" in intents:
        # For information-first work, preserve readable text regions and avoid
        # accidental text/text collisions. Overlay with the primary image is
        # not automatically penalized, but wide independent text regions help.
        width_support = min(1.0, derived["mean_text_width_ratio"] * 1.5)
        intent_fit = max(0.0, 0.65 * width_support + 0.35 * (1.0 - collision_penalty))
    else:
        intent_fit = 0.5

    retrieval_fit = float(retrieval.get("retrieval_score", 0.0))
    local_utility = 0.45 * retrieval_fit + 0.35 * intent_fit + 0.20 * hard_valid

    return {
        "pattern_id": retrieval["pattern_id"],
        "retrieval_fit": round(retrieval_fit, 4),
        "hard_valid": hard_valid,
        "intent_projection_fit": round(intent_fit, 4),
        "derived": derived,
        "selection_utility": round(local_utility, 4),
        "warning": "selection_utility is experiment-local comparison utility, not aesthetic truth"
    }


def select_pattern_after_projection(brief: dict[str, Any], patterns: list[dict[str, Any]], fixture: dict[str, Any], top_k: int = 3) -> dict[str, Any]:
    retrievals = retrieve_patterns(brief, patterns, top_k=top_k)
    candidates = []
    for retrieval in retrievals:
        projected, trace = project_pattern(fixture, retrieval["pattern_id"])
        evaluation = evaluate_projected_candidate(brief, retrieval, projected)
        candidates.append({
            "retrieval": retrieval,
            "projection": trace,
            "evaluation": evaluation,
            "model": projected,
        })

    survivors = [c for c in candidates if c["evaluation"]["hard_valid"] == 1.0]
    winner = max(survivors, key=lambda c: c["evaluation"]["selection_utility"], default=None)

    return {
        "retrievals": retrievals,
        "candidates": candidates,
        "winner": winner,
        "selected_model": winner["model"] if winner else fixture,
        "policy": "retrieve by contextual knowledge fit, then re-rank after projection using derived state and hard validation"
    }
