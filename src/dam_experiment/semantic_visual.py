from __future__ import annotations
import json
from pathlib import Path
from typing import Any


def load_semantic_evidence(path: str | Path) -> dict[str, Any]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_semantic_evidence(data)
    return data


def validate_semantic_evidence(data: dict[str, Any]) -> None:
    if not isinstance(data.get("regions", []), list):
        raise ValueError("semantic evidence regions must be a list")
    for index, region in enumerate(data.get("regions", [])):
        box = region.get("box") or {}
        for key in ("x", "y", "width", "height"):
            value = box.get(key)
            if value is None or not isinstance(value, (int, float)):
                raise ValueError(f"regions[{index}].box.{key} must be numeric")
        if box["width"] < 0 or box["height"] < 0:
            raise ValueError(f"regions[{index}] width/height must be non-negative")


def _area(box: dict[str, float]) -> float:
    return max(0.0, float(box.get("width", 0.0))) * max(0.0, float(box.get("height", 0.0)))


def _intersection(a: dict[str, float], b: dict[str, float]) -> float:
    left = max(float(a.get("x", 0.0)), float(b.get("x", 0.0)))
    top = max(float(a.get("y", 0.0)), float(b.get("y", 0.0)))
    right = min(float(a.get("x", 0.0)) + float(a.get("width", 0.0)), float(b.get("x", 0.0)) + float(b.get("width", 0.0)))
    bottom = min(float(a.get("y", 0.0)) + float(a.get("height", 0.0)), float(b.get("y", 0.0)) + float(b.get("height", 0.0)))
    return max(0.0, right - left) * max(0.0, bottom - top)


def _overlap_metrics(text_box: dict[str, float], semantic_box: dict[str, float]) -> dict[str, float]:
    inter = _intersection(text_box, semantic_box)
    text_area = _area(text_box)
    semantic_area = _area(semantic_box)
    return {
        "intersection_area": round(inter, 6),
        "text_coverage": round(inter / text_area, 4) if text_area else 0.0,
        "semantic_coverage": round(inter / semantic_area, 4) if semantic_area else 0.0,
    }


def _normalized_box(item: dict[str, Any]) -> dict[str, float]:
    return {
        "x": max(0.0, min(1.0, float(item.get("x", 0.0)))),
        "y": max(0.0, min(1.0, float(item.get("y", 0.0)))),
        "width": max(0.0, min(1.0, float(item.get("width", 0.0)))),
        "height": max(0.0, min(1.0, float(item.get("height", 0.0)))),
    }


def semantic_safe_grid(evidence: dict[str, Any], columns: int = 4, rows: int = 4) -> dict[str, Any]:
    """Rank coarse regions by semantic occupancy only.

    This is not visual negative-space analysis. It answers a narrower question:
    which regions avoid evidence-marked important subjects?
    """
    regions = evidence.get("regions", [])
    cells = []
    for row in range(rows):
        for col in range(columns):
            cell = {"x": col / columns, "y": row / rows, "width": 1 / columns, "height": 1 / rows}
            penalty = 0.0
            contributors = []
            for region in regions:
                importance = max(0.0, min(1.0, float(region.get("importance", 0.5))))
                overlap = _overlap_metrics(cell, region.get("box", {}))["text_coverage"]
                weighted = overlap * importance
                if weighted > 0:
                    contributors.append({"id": region.get("id"), "label": region.get("label"), "weighted_overlap": round(weighted, 4)})
                    penalty += weighted
            score = max(0.0, 1.0 - min(1.0, penalty))
            cells.append({"column": col, "row": row, "box": cell, "semantic_safe_score": round(score, 4), "contributors": contributors})
    ranked = sorted(cells, key=lambda c: c["semantic_safe_score"], reverse=True)
    return {"grid": {"columns": columns, "rows": rows}, "best_cells": ranked[:4], "cells": cells}


def evaluate_semantic_overlay(
    evidence: dict[str, Any],
    overlay_regions: list[dict[str, Any]],
    *,
    risk_threshold: float = 0.12,
) -> dict[str, Any]:
    """Compare proposed text regions with semantic importance regions.

    Evidence is provider-neutral. A detector/model may identify faces, people,
    products, logos, salient regions, or another important subject. DAM only
    consumes normalized boxes, labels, importance, confidence, and provenance.
    """
    validate_semantic_evidence(evidence)
    observations = []
    risks = []

    for overlay in overlay_regions:
        text_box = _normalized_box(overlay)
        for region in evidence.get("regions", []):
            semantic_box = _normalized_box(region.get("box", {}))
            metrics = _overlap_metrics(text_box, semantic_box)
            importance = max(0.0, min(1.0, float(region.get("importance", 0.5))))
            confidence = max(0.0, min(1.0, float(region.get("confidence", 1.0))))
            risk_value = metrics["semantic_coverage"] * importance * confidence
            if metrics["intersection_area"] > 0:
                observation = {
                    "overlay": overlay.get("id"),
                    "semantic_region": region.get("id"),
                    "label": region.get("label"),
                    "importance": importance,
                    "confidence": confidence,
                    **metrics,
                    "occlusion_risk": round(risk_value, 4),
                }
                observations.append(observation)
                if risk_value >= risk_threshold:
                    risks.append({
                        **observation,
                        "type": "subject-occlusion",
                        "status": "risk",
                        "reason": "overlay intersects an evidence-marked important semantic region",
                    })

    safe = semantic_safe_grid(evidence)
    return {
        "semantic_evidence_version": evidence.get("semantic_evidence_version", "0.1-experimental"),
        "provider": evidence.get("provider"),
        "observations": observations,
        "risks": risks,
        "safe_regions": safe,
        "resolved_axes": ["subject-occlusion", "semantic-text-safe-region"],
        "limitations": [
            "quality depends on the upstream semantic evidence provider",
            "bounding boxes do not represent exact masks or gaze/attention",
            "semantic-safe score is occupancy-based and must be combined with pixel legibility evidence",
        ],
        "policy": "semantic evidence is evidence, not aesthetic ground truth; preserve provider provenance and confidence",
    }
