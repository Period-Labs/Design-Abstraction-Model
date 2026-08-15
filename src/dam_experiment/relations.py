from __future__ import annotations
from copy import deepcopy
from typing import Any

from .engine import _objects, constraint_report, revision_record


def _locked(model: dict[str, Any], object_id: str, prop: str) -> bool:
    return any(
        c.get("type") == "preserve-property"
        and c.get("object") == object_id
        and c.get("property") == prop
        and c.get("hard", True)
        for c in model.get("constraints", [])
    )


def apply_relations(model: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Apply a minimal set of spatial relations.

    This is intentionally small: the experiment tests relation semantics and
    hard/soft conflict handling, not a production layout optimizer.
    """
    m = deepcopy(model)
    objs = _objects(m)
    actions: list[dict[str, Any]] = []

    for relation in m.get("relations", []):
        rtype = relation.get("type")

        if rtype == "align-left":
            anchor = objs[relation["anchor"]]
            target = objs[relation["target"]]
            requested_x = anchor["geometry"]["x"] + relation.get("offset", 0)
            if _locked(m, target["id"], "geometry"):
                actions.append({
                    "relation": rtype,
                    "target": target["id"],
                    "status": "blocked",
                    "reason": "geometry-preserved",
                })
                continue
            before = target["geometry"]["x"]
            target["geometry"]["x"] = requested_x
            actions.append({"relation": rtype, "target": target["id"], "before": before, "after": requested_x, "status": "applied"})

        elif rtype == "vertical-gap":
            above = objs[relation["above"]]
            below = objs[relation["below"]]
            preferred = float(relation.get("gap", 24))
            min_gap = float(relation.get("min_gap", 0))
            desired_y = above["geometry"]["y"] + above["geometry"]["height"] + preferred
            minimum_y = above["geometry"]["y"] + above["geometry"]["height"] + min_gap
            requested_y = max(desired_y, minimum_y)

            if _locked(m, below["id"], "geometry"):
                actual_gap = below["geometry"]["y"] - (above["geometry"]["y"] + above["geometry"]["height"])
                actions.append({
                    "relation": rtype,
                    "target": below["id"],
                    "status": "blocked",
                    "reason": "geometry-preserved",
                    "preferred_gap": preferred,
                    "actual_gap": actual_gap,
                    "soft_satisfied": abs(actual_gap - preferred) < 0.001,
                    "hard_satisfied": actual_gap >= min_gap,
                })
                continue

            before = below["geometry"]["y"]
            below["geometry"]["y"] = requested_y
            actions.append({
                "relation": rtype,
                "target": below["id"],
                "before": before,
                "after": requested_y,
                "preferred_gap": preferred,
                "status": "applied",
            })

    return m, actions


def relation_report(model: dict[str, Any]) -> list[dict[str, Any]]:
    objs = _objects(model)
    report = []
    for relation in model.get("relations", []):
        if relation.get("type") == "align-left":
            a = objs[relation["anchor"]]["geometry"]["x"] + relation.get("offset", 0)
            b = objs[relation["target"]]["geometry"]["x"]
            report.append({"relation": "align-left", "satisfied": abs(a - b) < 0.001})
        elif relation.get("type") == "vertical-gap":
            above = objs[relation["above"]]["geometry"]
            below = objs[relation["below"]]["geometry"]
            actual = below["y"] - (above["y"] + above["height"])
            preferred = float(relation.get("gap", 24))
            minimum = float(relation.get("min_gap", 0))
            report.append({
                "relation": "vertical-gap",
                "hard_satisfied": actual >= minimum,
                "soft_satisfied": abs(actual - preferred) < 0.001,
                "actual_gap": actual,
                "preferred_gap": preferred,
            })
    return report


def relation_aware_revision(model: dict[str, Any], operation: str = "apply-relations"):
    before = deepcopy(model)
    after, actions = apply_relations(model)
    record = revision_record(before, after, operation=operation, request={"relations": True}, applied={"actions": actions})
    record["relation_validation"] = relation_report(after)
    record["hard_validation"] = constraint_report(after)
    return after, record


def plan_art_direction(model: dict[str, Any], instruction: str) -> dict[str, Any]:
    """Map art-direction language to candidate operations, not fixed values.

    This deliberately returns hypotheses with rationale. A later critic/solver
    decides which candidates are safe and useful in context.
    """
    text = instruction.lower()
    candidates: list[dict[str, Any]] = []

    if any(k in instruction for k in ("上品", "落ち着", "洗練")) or any(k in text for k in ("refined", "calm", "elegant")):
        candidates.extend([
            {"operation": "reduce-density", "targets": ["spacing", "decoration"], "confidence": 0.64},
            {"operation": "review-typographic-contrast", "targets": ["typography"], "confidence": 0.58},
            {"operation": "review-palette-complexity", "targets": ["color"], "confidence": 0.51},
        ])

    if any(k in instruction for k in ("親しみ", "やわらか", "気軽")) or any(k in text for k in ("friendly", "approachable", "warm")):
        candidates.extend([
            {"operation": "reduce-formality", "targets": ["typography", "copy-tone"], "confidence": 0.60},
            {"operation": "increase-warmth", "targets": ["color", "image-treatment"], "confidence": 0.48},
        ])

    return {
        "instruction": instruction,
        "candidates": candidates,
        "policy": "candidate operations require contextual evaluation; no universal style-to-parameter mapping",
    }
