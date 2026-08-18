from __future__ import annotations

from html import escape
from typing import Any


def _nodes(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {n["id"]: n for n in model.get("nodes", []) if n.get("id")}


def _children(model: dict[str, Any], parent_id: str | None) -> list[dict[str, Any]]:
    return [n for n in model.get("nodes", []) if n.get("parent") == parent_id]


def _css_value(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def style_to_css(style: dict[str, Any]) -> str:
    parts = []
    for key, value in style.items():
        if value is None:
            continue
        css_key = key.replace("_", "-")
        parts.append(f"{css_key}:{_css_value(value)}")
    return ";".join(parts)


def _tag_for(node: dict[str, Any]) -> str:
    explicit = node.get("tag")
    if explicit:
        return explicit
    role = node.get("semantic_role")
    if node.get("asset"):
        return "img"
    return {
        "headline": "h2",
        "title": "h2",
        "description": "p",
        "caption": "figcaption",
        "navigation": "nav",
    }.get(role, "div")


def _render_node(model: dict[str, Any], node: dict[str, Any]) -> str:
    tag = _tag_for(node)
    attrs = [f'data-dam-id="{escape(node["id"], quote=True)}"']
    if node.get("semantic_role"):
        attrs.append(f'data-role="{escape(str(node["semantic_role"]), quote=True)}"')
    if node.get("class"):
        attrs.append(f'class="{escape(str(node["class"]), quote=True)}"')
    css = style_to_css(node.get("style", {}))
    if css:
        attrs.append(f'style="{escape(css, quote=True)}"')

    if tag == "img":
        attrs.append(f'src="{escape(str(node.get("asset", "")), quote=True)}"')
        attrs.append(f'alt="{escape(str(node.get("alt", "")), quote=True)}"')
        return f"<img {' '.join(attrs)}>"

    content = escape(str(node.get("content", "")))
    child_html = "".join(_render_node(model, child) for child in _children(model, node["id"]))
    return f"<{tag} {' '.join(attrs)}>{content}{child_html}</{tag}>"


def render_html_document(model: dict[str, Any], *, title: str = "DAM HTML") -> str:
    roots = _children(model, None)
    body = "".join(_render_node(model, node) for node in roots)
    return (
        "<!doctype html>\n"
        '<html lang="ja">\n'
        '<head><meta charset="utf-8">'
        f"<title>{escape(title)}</title></head>\n"
        f"<body>{body}</body>\n"
        "</html>\n"
    )
