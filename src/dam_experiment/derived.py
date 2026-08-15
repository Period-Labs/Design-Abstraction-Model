from __future__ import annotations
from typing import Any


def _objects(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {o["id"]: o for o in model.get("objects", [])}


def _area(g: dict[str, float]) -> float:
    return max(0.0, float(g["width"])) * max(0.0, float(g["height"]))


def _intersection(a: dict[str, float], b: dict[str, float]) -> float:
    x1 = max(a["x"], b["x"]); y1 = max(a["y"], b["y"])
    x2 = min(a["x"] + a["width"], b["x"] + b["width"])
    y2 = min(a["y"] + a["height"], b["y"] + b["height"])
    return max(0.0, x2 - x1) * max(0.0, y2 - y1)


def derive_visual_state(model: dict[str, Any]) -> dict[str, Any]:
    """Compute observable spatial properties from one projected DAM state.

    Metrics are descriptive. They are not aesthetic scores.
    """
    objs = _objects(model)
    canvas = model["canvas"]
    canvas_area = float(canvas["width"] * canvas["height"])
    hero = next((o for o in model.get("objects", []) if o.get("semantic_role") == "primary-visual"), objs.get("hero"))
    headline = objs.get("headline")
    date = objs.get("date")

    hero_area_ratio = _area(hero["geometry"]) / canvas_area if hero else 0.0
    headline_hero_overlap = 0.0
    date_hero_overlap = 0.0
    if hero and headline:
        headline_hero_overlap = _intersection(hero["geometry"], headline["geometry"]) / max(_area(headline["geometry"]), 1.0)
    if hero and date:
        date_hero_overlap = _intersection(hero["geometry"], date["geometry"]) / max(_area(date["geometry"]), 1.0)

    text_objects = [o for o in model.get("objects", []) if o.get("type") == "text"]
    text_width_ratios = [float(o["geometry"]["width"]) / float(canvas["width"]) for o in text_objects]

    collisions = []
    for i, a in enumerate(text_objects):
        for b in text_objects[i + 1:]:
            inter = _intersection(a["geometry"], b["geometry"])
            if inter > 0:
                collisions.append({"a": a["id"], "b": b["id"], "intersection_area": round(inter, 2)})

    return {
        "hero_area_ratio": round(hero_area_ratio, 4),
        "headline_over_primary_visual": round(headline_hero_overlap, 4),
        "date_over_primary_visual": round(date_hero_overlap, 4),
        "mean_text_width_ratio": round(sum(text_width_ratios) / len(text_width_ratios), 4) if text_width_ratios else 0.0,
        "text_collisions": collisions,
        "text_collision_count": len(collisions),
        "note": "Derived visual state is descriptive and must be interpreted against intent/context."
    }
