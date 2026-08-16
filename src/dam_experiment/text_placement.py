from __future__ import annotations
from typing import Any


def _cell_key(cell: dict[str, Any]) -> tuple[int, int]:
    return int(cell.get("column", 0)), int(cell.get("row", 0))


def _contrast_score(cell: dict[str, Any]) -> float:
    best = max(float(cell.get("white_text_contrast", 0.0)), float(cell.get("black_text_contrast", 0.0)))
    # Diagnostic normalization only; 7:1 maps to 1.0, not an aesthetic rule.
    return max(0.0, min(1.0, best / 7.0))


def recommend_text_placement(
    pixel_evidence: dict[str, Any] | None,
    semantic_analysis: dict[str, Any] | None,
    *,
    pixel_weight: float = 0.35,
    semantic_weight: float = 0.45,
    contrast_weight: float = 0.20,
    top_k: int = 4,
) -> dict[str, Any]:
    """Combine independent evidence axes into coarse text-placement candidates.

    The score is a local candidate utility, not a universal design-quality score.
    It intentionally retains the component axes so a later Critic/Human can
    understand why a placement was proposed.
    """
    pixel_cells = {
        _cell_key(c): c
        for c in ((pixel_evidence or {}).get("negative_space", {}) or {}).get("cells", [])
    }
    semantic_cells = {
        _cell_key(c): c
        for c in (((semantic_analysis or {}).get("safe_regions", {}) or {}).get("cells", []))
    }
    keys = sorted(set(pixel_cells) | set(semantic_cells))
    candidates = []

    total_weight = pixel_weight + semantic_weight + contrast_weight
    if total_weight <= 0:
        raise ValueError("text placement weights must sum to a positive value")

    for key in keys:
        pixel = pixel_cells.get(key, {})
        semantic = semantic_cells.get(key, {})
        quiet = float(pixel.get("negative_space_score", 0.5 if not pixel_cells else 0.0))
        semantic_safe = float(semantic.get("semantic_safe_score", 0.5 if not semantic_cells else 0.0))
        contrast = _contrast_score(pixel) if pixel else 0.5
        utility = (
            pixel_weight * quiet
            + semantic_weight * semantic_safe
            + contrast_weight * contrast
        ) / total_weight
        box = semantic.get("box")
        if not box and pixel:
            grid = (pixel_evidence or {}).get("negative_space", {}).get("grid", {"columns": 4, "rows": 4})
            cols = int(grid.get("columns", 4)); rows = int(grid.get("rows", 4))
            box = {"x": key[0] / cols, "y": key[1] / rows, "width": 1 / cols, "height": 1 / rows}
        candidates.append({
            "column": key[0],
            "row": key[1],
            "box": box,
            "pixel_negative_space": round(quiet, 4),
            "semantic_safe": round(semantic_safe, 4),
            "contrast_score": round(contrast, 4),
            "recommended_text_tone": pixel.get("recommended_text_tone"),
            "comparison_score": round(utility, 4),
            "semantic_contributors": semantic.get("contributors", []),
        })

    candidates.sort(key=lambda c: c["comparison_score"], reverse=True)
    return {
        "candidates": candidates[:top_k],
        "all_cells": candidates,
        "weights": {
            "pixel_negative_space": pixel_weight,
            "semantic_safe": semantic_weight,
            "contrast": contrast_weight,
        },
        "policy": "local evidence-combination utility only; Composition Strategy and typography footprint must validate the final placement",
    }
