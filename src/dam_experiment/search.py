from __future__ import annotations
from copy import deepcopy
from itertools import combinations
from typing import Any

from .engine import _objects, evaluate, increase_visual_prominence, validate
from .relations import apply_relations, relation_report


def _primary_visual_id(model: dict[str, Any]) -> str | None:
    obj = next((o for o in model.get("objects", []) if o.get("semantic_role") == "primary-visual"), None)
    return obj.get("id") if obj else None


def apply_candidate(model: dict[str, Any], candidate: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    """Apply one experimental design operation and return its trace.

    Operations are deliberately explicit and reversible. They are hypotheses,
    not universal mappings from art-direction language to visual parameters.
    """
    op = candidate.get("operation")

    if op == "increase-primary-visual":
        oid = candidate.get("object") or _primary_visual_id(model)
        if not oid:
            return deepcopy(model), {"operation": op, "status": "not-applicable", "reason": "no-primary-visual"}
        revised, record = increase_visual_prominence(model, oid, float(candidate.get("factor", 1.06)))
        return revised, {"operation": op, "status": "applied", "revision": record}

    if op == "increase-whitespace":
        m = deepcopy(model)
        amount = float(candidate.get("amount", 8))
        changed = 0
        for relation in m.get("relations", []):
            if relation.get("type") == "vertical-gap" and not relation.get("hard", False):
                relation["gap"] = float(relation.get("gap", 24)) + amount
                changed += 1
        if changed == 0:
            return m, {"operation": op, "status": "not-applicable", "reason": "no-soft-vertical-gap"}
        solved, actions = apply_relations(m)
        return solved, {"operation": op, "status": "applied", "changed_relations": changed, "relation_actions": actions}

    if op == "reduce-secondary-prominence":
        m = deepcopy(model)
        delta = float(candidate.get("delta", 0.05))
        changed = []
        for obj in m.get("objects", []):
            if obj.get("semantic_role") in {"description", "venue", "event-date"}:
                before = float(obj.get("visual_prominence", 0.5))
                obj["visual_prominence"] = round(max(0.0, before - delta), 3)
                changed.append(obj["id"])
        return m, {"operation": op, "status": "applied" if changed else "not-applicable", "objects": changed}

    return deepcopy(model), {"operation": op, "status": "unsupported"}


def apply_operations(model: dict[str, Any], operations: list[dict[str, Any]]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Apply a bounded sequence of operations to one baseline candidate."""
    current = deepcopy(model)
    traces = []
    for operation in operations:
        current, trace = apply_candidate(current, operation)
        traces.append(trace)
        if trace.get("status") not in {"applied", "not-applicable"}:
            break
    return current, traces


def _primary_visual_focus(model: dict[str, Any]) -> float:
    oid = _primary_visual_id(model)
    if not oid:
        return 0.0
    objs = _objects(model)
    target = float(objs[oid].get("visual_prominence", 0.0))
    others = [float(o.get("visual_prominence", 0.0)) for o in model.get("objects", []) if o.get("id") != oid]
    strongest_other = max(others, default=0.0)
    return max(0.0, min(1.0, 0.5 + (target - strongest_other)))


def _relation_score(model: dict[str, Any]) -> float:
    reports = relation_report(model)
    if not reports:
        return 1.0
    scores = []
    for r in reports:
        if "hard_satisfied" in r and not r["hard_satisfied"]:
            scores.append(0.0)
        elif "soft_satisfied" in r:
            scores.append(1.0 if r["soft_satisfied"] else 0.7)
        else:
            scores.append(1.0 if r.get("satisfied") else 0.0)
    return sum(scores) / len(scores)


def score_model(model: dict[str, Any], objective: str) -> dict[str, Any]:
    """Return diagnostic axes plus an objective-specific experimental score.

    The aggregate is only for candidate comparison inside one experiment. It is
    not a universal aesthetic score.
    """
    diagnostics = evaluate(model)
    hard_valid = 1.0 if not validate(model) else 0.0
    relation = _relation_score(model)

    if objective == "primary-visual-focus":
        objective_score = _primary_visual_focus(model)
    else:
        objective_score = 0.5

    aggregate = (0.50 * hard_valid) + (0.20 * relation) + (0.30 * objective_score)
    return {
        "objective": objective,
        "hard_valid": hard_valid,
        "relation_score": round(relation, 3),
        "objective_score": round(objective_score, 3),
        "diagnostics": diagnostics,
        "comparison_score": round(aggregate, 4),
        "warning": "comparison_score is local search utility, not an aesthetic quality score",
    }


def search_candidates(model: dict[str, Any], candidates: list[dict[str, Any]], objective: str) -> dict[str, Any]:
    """Apply, validate, critique, and rank single-operation candidates."""
    baseline = score_model(model, objective)
    trials = []

    for index, candidate in enumerate(candidates):
        revised, trace = apply_candidate(model, candidate)
        score = score_model(revised, objective)
        trials.append({"index": index, "candidate": candidate, "trace": trace, "score": score, "model": revised})

    applicable = [t for t in trials if t["trace"].get("status") == "applied" and t["score"]["hard_valid"] == 1.0]
    winner = max(applicable, key=lambda t: t["score"]["comparison_score"], default=None)

    return {
        "objective": objective,
        "baseline": baseline,
        "trials": trials,
        "winner": winner,
        "selected_model": winner["model"] if winner else deepcopy(model),
        "policy": "hard constraints gate candidates; critic axes compare surviving candidates",
    }


def bounded_search(model: dict[str, Any], operations: list[dict[str, Any]], objective: str, max_depth: int = 3, beam_width: int = 4) -> dict[str, Any]:
    """Explore small operation combinations without claiming global optimality.

    Every combination starts from the same baseline. Hard-invalid candidates are
    rejected. The beam retains only locally useful candidates at each depth.
    """
    baseline_score = score_model(model, objective)
    all_trials = []
    beam = []

    max_depth = max(1, min(max_depth, len(operations)))
    for depth in range(1, max_depth + 1):
        depth_trials = []
        for combo in combinations(operations, depth):
            revised, traces = apply_operations(model, list(combo))
            applied = any(t.get("status") == "applied" for t in traces)
            score = score_model(revised, objective)
            trial = {
                "operations": list(combo),
                "traces": traces,
                "score": score,
                "model": revised,
                "depth": depth,
            }
            all_trials.append(trial)
            if applied and score["hard_valid"] == 1.0:
                depth_trials.append(trial)

        depth_trials.sort(key=lambda t: t["score"]["comparison_score"], reverse=True)
        beam.extend(depth_trials[:beam_width])
        beam.sort(key=lambda t: t["score"]["comparison_score"], reverse=True)
        beam = beam[:beam_width]

    winner = beam[0] if beam else None
    return {
        "objective": objective,
        "baseline": baseline_score,
        "winner": winner,
        "selected_model": winner["model"] if winner else deepcopy(model),
        "beam": beam,
        "trials_evaluated": len(all_trials),
        "policy": "bounded combination search; hard constraints gate candidates; local utility ranks survivors",
    }
