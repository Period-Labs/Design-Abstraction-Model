from __future__ import annotations
from typing import Any

from .derived import derive_visual_state
from .engine import _wrap_text


def _objects(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {o["id"]: o for o in model.get("objects", [])}


def _line_count(obj: dict[str, Any]) -> int | None:
    if obj.get("type") != "text" or not obj.get("typography"):
        return None
    g = obj["geometry"]; t = obj["typography"]
    return len(_wrap_text(obj.get("content", ""), g["width"], t["font_size"]))


def critique_pattern(pattern: dict[str, Any], model: dict[str, Any]) -> dict[str, Any]:
    """Run an experimental Critic Profile derived from Pattern knowledge.

    Returned values are diagnostics with explicit unknowns. They must not be
    interpreted as objective aesthetic truth.
    """
    pid = pattern["id"]
    derived = derive_visual_state(model)
    objs = _objects(model)
    axes: dict[str, Any] = {}
    risks: list[dict[str, Any]] = []

    if pid == "poster-visual-overlay":
        axes["primary-visual-focus"] = min(1.0, derived["hero_area_ratio"] * 1.4)
        axes["message-visual-integration"] = max(derived["headline_over_primary_visual"], derived["date_over_primary_visual"])
        # Without real pixels/image analysis, contrast cannot be established.
        axes["overlay-legibility"] = None
        risks.append({
            "risk": "overlay-legibility-unknown",
            "status": "unknown",
            "reason": "primary visual pixel/color data is not available to the current critic"
        })

    elif pid == "editorial":
        sequence = [objs.get(k) for k in ("headline", "date", "body", "venue") if objs.get(k)]
        ys = [o["geometry"]["y"] for o in sequence]
        axes["reading-flow"] = 1.0 if ys == sorted(ys) else 0.0
        axes["text-collision-free"] = 1.0 if derived["text_collision_count"] == 0 else 0.0
        axes["spatial-consistency"] = 1.0 if sequence and max(o["geometry"]["x"] for o in sequence) - min(o["geometry"]["x"] for o in sequence) <= 24 else 0.6

        date_lines = _line_count(objs.get("date", {}))
        body_lines = _line_count(objs.get("body", {}))
        axes["date-fragmentation"] = 1.0 if date_lines == 1 else max(0.0, 1.0 - 0.35 * ((date_lines or 1) - 1))
        axes["body-measure"] = 1.0 if body_lines is not None and body_lines <= 4 else 0.7
        if date_lines and date_lines > 1:
            risks.append({
                "risk": "event-date-wrap",
                "status": "observed",
                "line_count": date_lines,
                "reason": "event-date is fragmented across lines in the projected geometry"
            })

    elif pid == "hero-dominant":
        axes["primary-visual-focus"] = min(1.0, derived["hero_area_ratio"] * 1.7)
        axes["information-separation"] = 1.0 if derived["headline_over_primary_visual"] == 0 and derived["date_over_primary_visual"] == 0 else 0.5
        axes["text-collision-free"] = 1.0 if derived["text_collision_count"] == 0 else 0.0
        axes["message-visual-integration"] = derived["headline_over_primary_visual"]

    numeric = [float(v) for v in axes.values() if isinstance(v, (int, float))]
    profile_score = sum(numeric) / len(numeric) if numeric else None

    return {
        "pattern_id": pid,
        "requested_axes": pattern.get("evaluation_axes", []),
        "axes": axes,
        "risks": risks,
        "profile_score": round(profile_score, 4) if profile_score is not None else None,
        "warning": "profile_score is an experimental within-profile diagnostic; scores across different critic profiles are not directly comparable"
    }
