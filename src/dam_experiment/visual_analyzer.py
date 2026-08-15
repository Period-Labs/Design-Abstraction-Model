from __future__ import annotations
from math import sqrt
from pathlib import Path
from statistics import fmean
from typing import Any


def _pil():
    try:
        from PIL import Image, ImageFilter, ImageStat
    except ImportError as exc:  # pragma: no cover - environment guard
        raise RuntimeError(
            "Visual Analyzer requires Pillow. Install requirements-visual.txt"
        ) from exc
    return Image, ImageFilter, ImageStat


def _relative_luminance(gray_0_255: float) -> float:
    # Grayscale luminance is sufficient for the v0.1 evidence model.
    s = max(0.0, min(1.0, gray_0_255 / 255.0))
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def _contrast_ratio(gray_0_255: float, text: str) -> float:
    bg = _relative_luminance(gray_0_255)
    fg = 1.0 if text == "white" else 0.0
    lighter, darker = max(bg, fg), min(bg, fg)
    return (lighter + 0.05) / (darker + 0.05)


def _region_box(normalized: dict[str, float], width: int, height: int) -> tuple[int, int, int, int]:
    x = max(0.0, min(1.0, float(normalized.get("x", 0.0))))
    y = max(0.0, min(1.0, float(normalized.get("y", 0.0))))
    w = max(0.0, min(1.0 - x, float(normalized.get("width", 1.0))))
    h = max(0.0, min(1.0 - y, float(normalized.get("height", 1.0))))
    left, top = int(x * width), int(y * height)
    right, bottom = max(left + 1, int((x + w) * width)), max(top + 1, int((y + h) * height))
    return left, top, min(width, right), min(height, bottom)


def _complexity(gray, edge, box, ImageStat) -> dict[str, float]:
    region = gray.crop(box)
    edge_region = edge.crop(box)
    stat = ImageStat.Stat(region)
    edge_stat = ImageStat.Stat(edge_region)
    mean = float(stat.mean[0])
    stddev = float(stat.stddev[0])
    edge_mean = float(edge_stat.mean[0])
    # Low variance + low edge energy approximates quiet/negative space.
    quiet = max(0.0, 1.0 - (0.55 * min(1.0, stddev / 64.0) + 0.45 * min(1.0, edge_mean / 64.0)))
    return {
        "mean_luminance_8bit": round(mean, 3),
        "luminance_stddev": round(stddev, 3),
        "edge_energy": round(edge_mean, 3),
        "negative_space_score": round(quiet, 4),
        "white_text_contrast": round(_contrast_ratio(mean, "white"), 3),
        "black_text_contrast": round(_contrast_ratio(mean, "black"), 3),
        "recommended_text_tone": "white" if _contrast_ratio(mean, "white") >= _contrast_ratio(mean, "black") else "black",
    }


def _grid_negative_space(gray, edge, ImageStat, columns: int = 4, rows: int = 4) -> dict[str, Any]:
    width, height = gray.size
    cells = []
    for row in range(rows):
        for col in range(columns):
            box = (
                int(col * width / columns),
                int(row * height / rows),
                int((col + 1) * width / columns),
                int((row + 1) * height / rows),
            )
            metrics = _complexity(gray, edge, box, ImageStat)
            cells.append({"column": col, "row": row, "box": box, **metrics})
    best = max(cells, key=lambda c: c["negative_space_score"], default=None)
    return {"grid": {"columns": columns, "rows": rows}, "best_cell": best, "cells": cells}


def _crop_load(source_size: tuple[int, int], target_aspect_ratio: float | None) -> dict[str, Any]:
    sw, sh = source_size
    source_ratio = sw / sh if sh else 1.0
    if not target_aspect_ratio or target_aspect_ratio <= 0:
        return {"target_aspect_ratio": None, "crop_required_fraction": None, "retained_fraction": None}

    target = float(target_aspect_ratio)
    if source_ratio > target:
        retained = target / source_ratio  # horizontal crop
        crop_axis = "horizontal"
    else:
        retained = source_ratio / target  # vertical crop
        crop_axis = "vertical"
    retained = max(0.0, min(1.0, retained))
    return {
        "source_aspect_ratio": round(source_ratio, 4),
        "target_aspect_ratio": round(target, 4),
        "retained_fraction": round(retained, 4),
        "crop_required_fraction": round(1.0 - retained, 4),
        "crop_axis": crop_axis,
    }


def analyze_image(
    path: str | Path,
    *,
    overlay_regions: list[dict[str, Any]] | None = None,
    target_aspect_ratio: float | None = None,
    max_analysis_size: int = 512,
) -> dict[str, Any]:
    """Return deterministic pixel evidence for a visual asset.

    v0.1 intentionally avoids semantic subject detection. Metrics describe
    luminance/complexity/crop pressure and are evidence for a later critic,
    not an aesthetic score.
    """
    Image, ImageFilter, ImageStat = _pil()
    source = Path(path)
    with Image.open(source) as im:
        im = im.convert("RGB")
        original_size = im.size
        scale = min(1.0, max_analysis_size / max(im.size)) if max(im.size) else 1.0
        if scale < 1.0:
            im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))))
        gray = im.convert("L")
        edge = gray.filter(ImageFilter.FIND_EDGES)
        global_stat = ImageStat.Stat(gray)
        global_edge = ImageStat.Stat(edge)

        regions = []
        for item in overlay_regions or []:
            box = _region_box(item, gray.width, gray.height)
            regions.append({
                "id": item.get("id"),
                "normalized_box": {k: item.get(k) for k in ("x", "y", "width", "height")},
                "pixel_box": box,
                **_complexity(gray, edge, box, ImageStat),
            })

        grid = _grid_negative_space(gray, edge, ImageStat)
        mean = float(global_stat.mean[0])
        stddev = float(global_stat.stddev[0])
        edge_mean = float(global_edge.mean[0])

    return {
        "analyzer_version": "0.1-experimental",
        "path": str(source),
        "source_size": {"width": original_size[0], "height": original_size[1]},
        "analysis_size": {"width": gray.width, "height": gray.height},
        "global": {
            "mean_luminance_8bit": round(mean, 3),
            "luminance_stddev": round(stddev, 3),
            "edge_energy": round(edge_mean, 3),
        },
        "crop": _crop_load(original_size, target_aspect_ratio),
        "overlay_regions": regions,
        "negative_space": grid,
        "limitations": [
            "no semantic subject detection",
            "overlay mapping assumes the analyzed image maps directly to the target region; cover-crop transform is not modeled yet",
            "contrast metrics use regional grayscale means and do not guarantee glyph-level readability",
        ],
        "policy": "pixel evidence only; do not interpret as universal design quality",
    }
