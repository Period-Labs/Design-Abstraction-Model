from __future__ import annotations
from copy import deepcopy
import json
import math
from pathlib import Path
from typing import Any


def load_model(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save_model(model: dict[str, Any], path: str | Path) -> None:
    Path(path).write_text(json.dumps(model, ensure_ascii=False, indent=2), encoding="utf-8")


def _objects(model):
    return {o["id"]: o for o in model["objects"]}


def _wrap_text(text: str, width: float, font_size: float) -> list[str]:
    lines, current, used = [], "", 0.0
    limit = max(width / font_size, 1.0)
    for ch in text:
        if ch == "\n":
            lines.append(current)
            current, used = "", 0.0
            continue
        cost = 0.55 if ord(ch) < 128 else 1.0
        if current and used + cost > limit:
            lines.append(current)
            current, used = ch, cost
        else:
            current += ch
            used += cost
    if current or not lines:
        lines.append(current)
    return lines


def layout_text_object(obj: dict[str, Any]) -> dict[str, Any]:
    if obj.get("type") != "text":
        return obj
    t, g = obj["typography"], obj["geometry"]
    lines = _wrap_text(obj["content"], g["width"], t["font_size"])
    line_px = t["font_size"] * t.get("line_height", 1.2)
    g["height"] = math.ceil(len(lines) * line_px)
    obj["_derived"] = {"lines": lines, "line_count": len(lines)}
    return obj


def reflow(model: dict[str, Any]) -> dict[str, Any]:
    m = deepcopy(model)
    objs = _objects(m)
    ordered = next((r["items"] for r in m.get("relations", []) if r.get("type") == "reading-sequence"), [])
    for o in m["objects"]:
        layout_text_object(o)
    gap = 24
    prev_bottom = None
    for oid in ordered:
        o = objs[oid]
        g = o["geometry"]
        if prev_bottom is not None and g["y"] < prev_bottom + gap:
            g["y"] = prev_bottom + gap
        prev_bottom = g["y"] + g["height"]
    return m


def revise_copy(model: dict[str, Any], object_id: str, new_content: str):
    before = deepcopy(model)
    m = deepcopy(model)
    _objects(m)[object_id]["content"] = new_content
    m = reflow(m)
    return m, diff_models(before, m)


def increase_visual_prominence(model: dict[str, Any], object_id: str, factor: float = 1.12,
                               preserve: tuple[str, ...] = ("content", "asset")):
    before = deepcopy(model)
    m = deepcopy(model)
    objs = _objects(m)
    obj = objs[object_id]
    g = obj["geometry"]
    cx, cy = g["x"] + g["width"] / 2, g["y"] + g["height"] / 2
    new_w, new_h = g["width"] * factor, g["height"] * factor
    g["width"], g["height"] = round(new_w, 2), round(new_h, 2)
    g["x"], g["y"] = round(cx - new_w / 2, 2), round(cy - new_h / 2, 2)
    obj["visual_prominence"] = min(1.0, round(obj.get("visual_prominence", 0.5) + 0.08, 3))
    for other in m["objects"]:
        if other["id"] != object_id and other.get("visual_prominence", 0) > 0.7:
            other["visual_prominence"] = round(max(0.0, other["visual_prominence"] - 0.05), 3)
    m = reflow(m)
    d = diff_models(before, m)
    before_obj = _objects(before)[object_id]
    after_obj = _objects(m)[object_id]
    d["preserve_assertions"] = {key: before_obj.get(key) == after_obj.get(key) for key in preserve}
    return m, d


def diff_models(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    b, a = _objects(before), _objects(after)
    changes = []
    for oid in b.keys() | a.keys():
        if oid not in b or oid not in a:
            changes.append({"object": oid, "kind": "add-remove"})
            continue
        for key in ("content", "asset", "geometry", "typography", "visual_prominence"):
            if b[oid].get(key) != a[oid].get(key):
                changes.append({"object": oid, "property": key, "before": b[oid].get(key), "after": a[oid].get(key)})
    return {"changes": changes}


def validate(model: dict[str, Any]) -> list[str]:
    errors = []
    c = model["canvas"]
    w, h = c["width"], c["height"]
    for o in model["objects"]:
        g = o["geometry"]
        if g["x"] < 0 or g["y"] < 0 or g["x"] + g["width"] > w or g["y"] + g["height"] > h:
            errors.append(f'{o["id"]}: outside canvas')
    return errors


def render_svg(model: dict[str, Any]) -> str:
    m = reflow(model)
    c = m["canvas"]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{c["width"]}" height="{c["height"]}" viewBox="0 0 {c["width"]} {c["height"]}">',
        '<rect width="100%" height="100%" fill="white"/>'
    ]
    for o in m["objects"]:
        g = o["geometry"]
        if o["type"] == "image":
            out.append(f'<rect x="{g["x"]}" y="{g["y"]}" width="{g["width"]}" height="{g["height"]}" fill="#ddd"/>')
            out.append(f'<text x="{g["x"] + 16}" y="{g["y"] + 32}" font-size="18">IMAGE: {o.get("asset", "")}</text>')
        elif o["type"] == "text":
            t = o["typography"]
            lines = o.get("_derived", {}).get("lines") or _wrap_text(o["content"], g["width"], t["font_size"])
            y = g["y"] + t["font_size"]
            out.append(f'<text x="{g["x"]}" y="{y}" font-family="{t["font_family"]}" font-size="{t["font_size"]}" font-weight="{t["weight"]}">')
            for i, line in enumerate(lines):
                dy = 0 if i == 0 else t["font_size"] * t.get("line_height", 1.2)
                out.append(f'<tspan x="{g["x"]}" dy="{dy}">{_escape(line)}</tspan>')
            out.append('</text>')
    out.append('</svg>')
    return "\n".join(out)


def _escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
