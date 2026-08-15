from __future__ import annotations
from copy import deepcopy
from typing import Any

from .critics import critique_pattern
from .engine import _wrap_text


def _objects(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {o["id"]: o for o in model.get("objects", [])}


def repair_editorial_date_wrap(model: dict[str, Any], min_gap_to_hero: float = 8.0) -> tuple[dict[str, Any], dict[str, Any]]:
    """Repair event-date wrapping while preserving content.

    Prefer widening the date region into available space. If that is not enough,
    reduce font size within a conservative floor. This is an experiment-specific
    repair policy, not a universal typography rule.
    """
    m = deepcopy(model)
    objs = _objects(m)
    date = objs["date"]
    hero = objs["hero"]
    t = date["typography"]
    g = date["geometry"]
    before = {"width": g["width"], "font_size": t["font_size"]}

    def line_count() -> int:
        return len(_wrap_text(date["content"], g["width"], t["font_size"]))

    if line_count() == 1:
        return m, {"status":"not-needed","operation":"repair-event-date-wrap","before":before,"after":before}

    available_width = max(g["width"], hero["geometry"]["x"] - min_gap_to_hero - g["x"])
    g["width"] = round(available_width, 2)
    strategy = ["widen-date-region"]

    floor = 20.0
    while line_count() > 1 and t["font_size"] > floor:
        t["font_size"] = round(t["font_size"] - 1.0, 2)
        strategy.append("reduce-date-font-size")

    after = {"width": g["width"], "font_size": t["font_size"], "line_count": line_count()}
    status = "repaired" if line_count() == 1 else "unresolved"
    return m, {
        "status": status,
        "operation": "repair-event-date-wrap",
        "strategy": strategy,
        "preserve": {"content": True},
        "before": before,
        "after": after,
    }


def critic_guided_repair(pattern: dict[str, Any], model: dict[str, Any]) -> dict[str, Any]:
    """Attempt only repairs supported by explicit critic observations."""
    before_critique = critique_pattern(pattern, model)
    current = deepcopy(model)
    repairs = []

    if pattern["id"] == "editorial" and any(r.get("risk") == "event-date-wrap" for r in before_critique["risks"]):
        current, repair = repair_editorial_date_wrap(current)
        repairs.append(repair)

    # Overlay legibility remains unknown until pixel/color information exists.
    unresolved = [r for r in before_critique["risks"] if r.get("status") == "unknown"]
    after_critique = critique_pattern(pattern, current)

    return {
        "model": current,
        "before_critique": before_critique,
        "repairs": repairs,
        "after_critique": after_critique,
        "unresolved_unknowns": unresolved,
        "policy": "repair observed, explainable failures only; do not invent fixes for unknown visual evidence"
    }
