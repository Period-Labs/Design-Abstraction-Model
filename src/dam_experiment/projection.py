from __future__ import annotations
from copy import deepcopy
from typing import Any

from .engine import _objects


def _set_geom(obj: dict[str, Any], *, x=None, y=None, width=None, height=None) -> None:
    g = obj["geometry"]
    if x is not None: g["x"] = x
    if y is not None: g["y"] = y
    if width is not None: g["width"] = width
    if height is not None: g["height"] = height


def project_pattern(model: dict[str, Any], pattern_id: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """Project one experimental Design Knowledge Pattern onto a DAM state.

    This adapter is intentionally explicit. Pattern retrieval and pattern
    projection are separate concerns: retrieval selects a strategy candidate;
    projection translates that strategy into the current document geometry.
    """
    m = deepcopy(model)
    objs = _objects(m)
    trace: dict[str, Any] = {"pattern_id": pattern_id, "status": "applied", "operations": []}

    if pattern_id == "poster-visual-overlay":
        hero = objs["hero"]
        headline = objs["headline"]
        date = objs["date"]
        body = objs["body"]
        venue = objs["venue"]

        _set_geom(hero, x=0, y=0, width=794, height=790)
        _set_geom(headline, x=64, y=92, width=650, height=150)
        headline.setdefault("typography", {})["font_size"] = 68
        headline["visual_prominence"] = 0.98
        headline["render_style"] = {"fill": "#ffffff", "overlay": True}
        _set_geom(date, x=68, y=250, width=420, height=58)
        date.setdefault("typography", {})["font_size"] = 30
        date["render_style"] = {"fill": "#ffffff", "overlay": True}
        _set_geom(body, x=72, y=842, width=650, height=110)
        _set_geom(venue, x=72, y=980, width=650, height=62)
        trace["operations"] = ["expand-primary-visual-to-background-region", "overlay-primary-message-on-visual", "separate-secondary-information"]

    elif pattern_id == "hero-dominant":
        hero = objs["hero"]
        headline = objs["headline"]
        date = objs["date"]
        body = objs["body"]
        venue = objs["venue"]
        _set_geom(headline, x=72, y=70, width=650, height=100)
        headline.setdefault("typography", {})["font_size"] = 58
        _set_geom(date, x=72, y=184, width=420, height=46)
        _set_geom(hero, x=44, y=252, width=706, height=560)
        _set_geom(body, x=78, y=846, width=638, height=96)
        _set_geom(venue, x=78, y=970, width=638, height=58)
        trace["operations"] = ["enlarge-primary-visual-region", "retain-separated-headline", "compress-secondary-information"]

    elif pattern_id == "editorial":
        hero = objs["hero"]
        headline = objs["headline"]
        date = objs["date"]
        body = objs["body"]
        venue = objs["venue"]
        _set_geom(headline, x=64, y=70, width=360, height=150)
        headline.setdefault("typography", {})["font_size"] = 52
        _set_geom(date, x=64, y=250, width=300, height=54)
        _set_geom(hero, x=400, y=72, width=330, height=420)
        _set_geom(body, x=64, y=430, width=290, height=230)
        _set_geom(venue, x=64, y=700, width=310, height=90)
        trace["operations"] = ["split-information-and-visual-columns", "group-textual-information", "preserve-reading-space"]

    else:
        return deepcopy(model), {"pattern_id": pattern_id, "status": "unsupported", "operations": []}

    m["applied_pattern"] = pattern_id
    return m, trace
