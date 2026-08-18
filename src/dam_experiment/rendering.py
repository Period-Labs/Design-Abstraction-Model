from __future__ import annotations
from typing import Any

from .engine import _escape, _wrap_text, reflow


def _layer(obj: dict[str, Any]) -> int:
    if "layer" in obj:
        return int(obj["layer"])
    if obj.get("type") == "image":
        return 10
    if obj.get("render_style", {}).get("overlay"):
        return 30
    return 20


def render_svg_layered(model: dict[str, Any]) -> str:
    """Render SVG using explicit/derived z-order and render_style.

    This remains an experimental renderer, but unlike the original reference
    renderer it can express foreground text over a primary visual.
    """
    m = reflow(model)
    c = m["canvas"]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{c["width"]}" height="{c["height"]}" viewBox="0 0 {c["width"]} {c["height"]}">',
        '<rect width="100%" height="100%" fill="white"/>',
    ]

    for o in sorted(m["objects"], key=_layer):
        g = o["geometry"]
        style = o.get("render_style", {})
        if o["type"] == "image":
            fill = style.get("placeholder_fill", "#777")
            out.append(f'<rect x="{g["x"]}" y="{g["y"]}" width="{g["width"]}" height="{g["height"]}" fill="{fill}"/>')
            out.append(f'<text x="{g["x"] + 18}" y="{g["y"] + 32}" font-size="16" fill="#eee">PRIMARY VISUAL</text>')
        elif o["type"] == "text":
            t = o["typography"]
            fill = style.get("fill", "#111")
            lines = o.get("_derived", {}).get("lines") or _wrap_text(o["content"], g["width"], t["font_size"])
            y = g["y"] + t["font_size"]
            out.append(f'<text x="{g["x"]}" y="{y}" font-family="{t.get("font_family", "sans-serif")}" font-size="{t["font_size"]}" font-weight="{t.get("weight", 400)}" fill="{fill}">')
            for i, line in enumerate(lines):
                dy = 0 if i == 0 else t["font_size"] * t.get("line_height", 1.2)
                out.append(f'<tspan x="{g["x"]}" dy="{dy}">{_escape(line)}</tspan>')
            out.append('</text>')

    out.append('</svg>')
    return "\n".join(out)
