from __future__ import annotations
from copy import deepcopy
import json
import math
from pathlib import Path
from typing import Any


class ConstraintViolation(ValueError):
    pass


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
    # Some structural/search fixtures intentionally omit presentation details.
    # Reflow must not crash simply because typography is not authored yet.
    if not obj.get("typography") or not obj.get("geometry"):
        return obj
    t, g = obj["typography"], obj["geometry"]
    if not t.get("font_size") or not g.get("width"):
        return obj
    lines = _wrap_text(obj.get("content", ""), g["width"], t["font_size"])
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
        if oid not in objs or not objs[oid].get("geometry"):
            continue
        o = objs[oid]
        g = o["geometry"]
        if prev_bottom is not None and g["y"] < prev_bottom + gap:
            g["y"] = prev_bottom + gap
        prev_bottom = g["y"] + g["height"]
    return m


def _property_locked(model: dict[str, Any], object_id: str, prop: str) -> bool:
    for c in model.get("constraints", []):
        if c.get("type") == "preserve-property" and c.get("object") == object_id and c.get("property") == prop:
            return bool(c.get("hard", True))
    return False


def _assert_unlocked(model: dict[str, Any], object_id: str, prop: str) -> None:
    if _property_locked(model, object_id, prop):
        raise ConstraintViolation(f"{object_id}.{prop} is preserved by a hard constraint")


def revise_copy(model: dict[str, Any], object_id: str, new_content: str):
    _assert_unlocked(model, object_id, "content")
    before = deepcopy(model)
    m = deepcopy(model)
    _objects(m)[object_id]["content"] = new_content
    m = reflow(m)
    record = revision_record(before, m, operation="revise-copy", request={"object": object_id, "content": new_content}, applied={"object": object_id, "content": new_content})
    return m, record


def _fit_scale_inside_canvas(model: dict[str, Any], object_id: str, requested_factor: float):
    obj = _objects(model)[object_id]
    g = obj["geometry"]
    c = model["canvas"]
    cx, cy = g["x"] + g["width"] / 2, g["y"] + g["height"] / 2
    left_room = 2 * min(cx, c["width"] - cx)
    top_room = 2 * min(cy, c["height"] - cy)
    max_factor_x = left_room / g["width"] if g["width"] else 1.0
    max_factor_y = top_room / g["height"] if g["height"] else 1.0
    max_factor = max(0.0, min(max_factor_x, max_factor_y))
    applied = min(requested_factor, max_factor)
    adjustments = []
    if applied < requested_factor:
        adjustments.append({"constraint": "inside-canvas", "requested_factor": requested_factor, "applied_factor": round(applied, 4), "resolution": "cap-scale"})
    return applied, adjustments


def increase_visual_prominence(model: dict[str, Any], object_id: str, factor: float = 1.12, preserve: tuple[str, ...] = ("content", "asset")):
    before = deepcopy(model)
    m = deepcopy(model)
    objs = _objects(m)
    obj = objs[object_id]
    _assert_unlocked(m, object_id, "geometry")
    applied_factor, adjustments = _fit_scale_inside_canvas(m, object_id, factor)
    g = obj["geometry"]
    cx, cy = g["x"] + g["width"] / 2, g["y"] + g["height"] / 2
    new_w, new_h = g["width"] * applied_factor, g["height"] * applied_factor
    g["width"], g["height"] = round(new_w, 2), round(new_h, 2)
    g["x"], g["y"] = round(cx - new_w / 2, 2), round(cy - new_h / 2, 2)
    obj["visual_prominence"] = min(1.0, round(obj.get("visual_prominence", 0.5) + 0.08, 3))
    for other in m["objects"]:
        if other["id"] != object_id and other.get("visual_prominence", 0) > 0.7:
            other["visual_prominence"] = round(max(0.0, other["visual_prominence"] - 0.05), 3)
    m = reflow(m)
    before_obj = _objects(before)[object_id]
    after_obj = _objects(m)[object_id]
    record = revision_record(before, m, operation="increase-visual-prominence", request={"object": object_id, "factor": factor, "preserve": list(preserve)}, applied={"object": object_id, "factor": round(applied_factor, 4)}, constraint_adjustments=adjustments)
    record["preserve_assertions"] = {key: before_obj.get(key) == after_obj.get(key) for key in preserve}
    return m, record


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


def revision_record(before: dict[str, Any], after: dict[str, Any], operation: str, request: dict[str, Any], applied: dict[str, Any], constraint_adjustments=None):
    return {"operation": operation, "request": request, "applied": applied, "constraint_adjustments": constraint_adjustments or [], "diff": diff_models(before, after)["changes"], "validation": constraint_report(after)}


def constraint_report(model: dict[str, Any]) -> list[dict[str, Any]]:
    report = []
    c = model["canvas"]
    w, h = c["width"], c["height"]
    for o in model["objects"]:
        g = o.get("geometry")
        if not g:
            continue
        ok = not (g["x"] < 0 or g["y"] < 0 or g["x"] + g["width"] > w or g["y"] + g["height"] > h)
        report.append({"constraint": "inside-canvas", "object": o["id"], "hard": True, "satisfied": ok})
    return report


def validate(model: dict[str, Any]) -> list[str]:
    return [f'{r["object"]}: {r["constraint"]}' for r in constraint_report(model) if r["hard"] and not r["satisfied"]]


def evaluate(model: dict[str, Any]) -> dict[str, Any]:
    """Minimal multi-axis evaluator. Scores are diagnostics, not aesthetic truth."""
    m = reflow(model)
    report = constraint_report(m)
    hard = [r for r in report if r["hard"]]
    constraint_score = 1.0 if not hard else sum(1 for r in hard if r["satisfied"]) / len(hard)
    objs = _objects(m)
    sequence = next((r["items"] for r in m.get("relations", []) if r.get("type") == "reading-sequence"), [])
    order_ok = True
    last_y = -float("inf")
    for oid in sequence:
        if oid not in objs or not objs[oid].get("geometry"):
            continue
        y = objs[oid]["geometry"]["y"]
        if y < last_y:
            order_ok = False
            break
        last_y = y
    headline = next((o for o in m["objects"] if o.get("semantic_role") == "headline"), None)
    hierarchy_score = None
    if headline:
        max_other = max((o.get("visual_prominence", 0) for o in m["objects"] if o["id"] != headline["id"]), default=0)
        hierarchy_score = 1.0 if headline.get("visual_prominence", 0) >= max_other else 0.5
    return {"constraint_satisfaction": round(constraint_score, 3), "reading_order": 1.0 if order_ok else 0.0, "headline_hierarchy": hierarchy_score, "note": "Experimental diagnostics only; not an aesthetic quality score."}


def render_svg(model: dict[str, Any]) -> str:
    m = reflow(model)
    c = m["canvas"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{c["width"]}" height="{c["height"]}" viewBox="0 0 {c["width"]} {c["height"]}">', '<rect width="100%" height="100%" fill="white"/>']
    for o in m["objects"]:
        g = o.get("geometry")
        if not g:
            continue
        if o["type"] == "image":
            out.append(f'<rect x="{g["x"]}" y="{g["y"]}" width="{g["width"]}" height="{g["height"]}" fill="#ddd"/>')
            out.append(f'<text x="{g["x"] + 16}" y="{g["y"] + 32}" font-size="18">IMAGE: {o.get("asset", "")}</text>')
        elif o["type"] == "text" and o.get("typography"):
            t = o["typography"]
            lines = o.get("_derived", {}).get("lines") or _wrap_text(o.get("content", ""), g["width"], t["font_size"])
            y = g["y"] + t["font_size"]
            out.append(f'<text x="{g["x"]}" y="{y}" font-family="{t.get("font_family", "sans-serif")}" font-size="{t["font_size"]}" font-weight="{t.get("weight", 400)}">')
            for i, line in enumerate(lines):
                dy = 0 if i == 0 else t["font_size"] * t.get("line_height", 1.2)
                out.append(f'<tspan x="{g["x"]}" dy="{dy}">{_escape(line)}</tspan>')
            out.append('</text>')
    out.append('</svg>')
    return "\n".join(out)


def _escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")