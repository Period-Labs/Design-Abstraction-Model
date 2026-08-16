from __future__ import annotations
from copy import deepcopy
from typing import Any


def _objects(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {o["id"]: o for o in model.get("objects", []) if o.get("id")}


def capture_struct(model: dict[str, Any], struct: dict[str, Any]) -> dict[str, Any]:
    """Capture the internal geometric relations of an experimental Struct.

    Struct is deliberately provisional. This captures relationships that should
    survive a group-level transformation without turning them into universal
    layout rules.
    """
    objects = _objects(model)
    members = list(struct.get("members", []))
    anchor_id = struct.get("anchor") or (members[0] if members else None)
    if not anchor_id or anchor_id not in objects:
        raise ValueError("struct anchor must reference an existing member")
    anchor_g = objects[anchor_id].get("geometry") or {}
    ax, ay = float(anchor_g.get("x", 0)), float(anchor_g.get("y", 0))
    captured = []
    for oid in members:
        if oid not in objects or not objects[oid].get("geometry"):
            raise ValueError(f"struct member {oid} requires geometry")
        g = objects[oid]["geometry"]
        captured.append({
            "id": oid,
            "dx": round(float(g.get("x", 0)) - ax, 6),
            "dy": round(float(g.get("y", 0)) - ay, 6),
            "width": g.get("width"),
            "height": g.get("height"),
        })
    return {
        "id": struct.get("id"),
        "kind": struct.get("kind", "struct"),
        "anchor": anchor_id,
        "members": members,
        "captured_geometry": captured,
        "preserved_relations": struct.get("preserved_relations", ["relative-position", "member-size"]),
    }


def move_struct(model: dict[str, Any], captured: dict[str, Any], *, anchor_x: float, anchor_y: float) -> tuple[dict[str, Any], dict[str, Any]]:
    """Translate all Struct members while preserving captured internal geometry."""
    revised = deepcopy(model)
    objects = _objects(revised)
    before = {}
    after = {}
    for item in captured.get("captured_geometry", []):
        oid = item["id"]
        obj = objects.get(oid)
        if not obj or not obj.get("geometry"):
            return deepcopy(model), {"status": "not-applicable", "reason": f"missing-member:{oid}"}
        g = obj["geometry"]
        before[oid] = deepcopy(g)
        g["x"] = round(float(anchor_x) + float(item["dx"]), 3)
        g["y"] = round(float(anchor_y) + float(item["dy"]), 3)
        after[oid] = deepcopy(g)
        obj.setdefault("revision_provenance", []).append({
            "operation": "move-struct",
            "struct": captured.get("id"),
            "anchor": captured.get("anchor"),
        })
    return revised, {
        "status": "applied",
        "operation": "move-struct",
        "struct": captured.get("id"),
        "anchor": captured.get("anchor"),
        "before": before,
        "after": after,
    }


def validate_struct_preservation(before_model: dict[str, Any], after_model: dict[str, Any], captured: dict[str, Any], tolerance: float = 1e-6) -> dict[str, Any]:
    """Validate that captured relative geometry and member size survived."""
    before = _objects(before_model)
    after = _objects(after_model)
    anchor = captured["anchor"]
    failures = []
    for oid in captured.get("members", []):
        if oid not in before or oid not in after:
            failures.append({"member": oid, "type": "missing-member"})
            continue
        bg, ag = before[oid]["geometry"], after[oid]["geometry"]
        ba, aa = before[anchor]["geometry"], after[anchor]["geometry"]
        bdx = float(bg["x"]) - float(ba["x"]); bdy = float(bg["y"]) - float(ba["y"])
        adx = float(ag["x"]) - float(aa["x"]); ady = float(ag["y"]) - float(aa["y"])
        if abs(bdx - adx) > tolerance or abs(bdy - ady) > tolerance:
            failures.append({"member": oid, "type": "relative-position", "before": [bdx, bdy], "after": [adx, ady]})
        if bg.get("width") != ag.get("width") or bg.get("height") != ag.get("height"):
            failures.append({"member": oid, "type": "member-size"})
    return {"satisfied": not failures, "failures": failures}
