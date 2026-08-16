from __future__ import annotations
from copy import deepcopy
from typing import Any


def _objects(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {o["id"]: o for o in model.get("objects", []) if o.get("id")}


def _relation_refs(relation: dict[str, Any]) -> set[str]:
    """Extract object references from currently supported relation shapes."""
    refs: set[str] = set()
    for key in ("anchor", "target", "above", "below"):
        value = relation.get(key)
        if isinstance(value, str):
            refs.add(value)
    for value in relation.get("items", []) if isinstance(relation.get("items", []), list) else []:
        if isinstance(value, str):
            refs.add(value)
    return refs


def classify_struct_relations(model: dict[str, Any], struct: dict[str, Any]) -> dict[str, Any]:
    """Partition relations by whether they are internal, external, or unrelated."""
    members = set(struct.get("members", []))
    internal = []
    external = []
    unrelated = []
    unresolved = []
    for relation in model.get("relations", []):
        refs = _relation_refs(relation)
        if not refs:
            unresolved.append(relation)
        elif refs <= members:
            internal.append(relation)
        elif refs & members:
            external.append(relation)
        else:
            unrelated.append(relation)
    return {
        "struct": struct.get("id"),
        "internal": deepcopy(internal),
        "external": deepcopy(external),
        "unrelated": deepcopy(unrelated),
        "unresolved": deepcopy(unresolved),
        "policy": "internal relations are preserved by Struct transforms; external relations must be re-evaluated after the Struct moves",
    }


def capture_struct(model: dict[str, Any], struct: dict[str, Any]) -> dict[str, Any]:
    """Capture the internal geometric relations of an experimental Struct."""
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
        "relation_boundary": classify_struct_relations(model, struct),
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
        "internal_relations_preserved": captured.get("relation_boundary", {}).get("internal", []),
        "external_relations_require_review": captured.get("relation_boundary", {}).get("external", []),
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


def guarded_member_geometry_edit(
    model: dict[str, Any],
    captured: dict[str, Any],
    object_id: str,
    geometry_patch: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Apply a member edit only when current executable Struct invariants survive.

    v0.1 enforces geometric invariants only. A rejected edit should later be
    handled by an explicit Struct recompose/dissolve operation, not silently
    applied to one member.
    """
    if object_id not in set(captured.get("members", [])):
        return deepcopy(model), {"status": "not-applicable", "reason": "object-not-in-struct"}
    trial = deepcopy(model)
    obj = _objects(trial).get(object_id)
    if not obj or not obj.get("geometry"):
        return deepcopy(model), {"status": "not-applicable", "reason": "missing-member-geometry"}
    before = deepcopy(obj["geometry"])
    for key, value in geometry_patch.items():
        if key in {"x", "y", "width", "height"}:
            obj["geometry"][key] = value
    report = validate_struct_preservation(model, trial, captured)
    if not report["satisfied"]:
        return deepcopy(model), {
            "status": "rejected",
            "reason": "struct-invariant-violation",
            "object": object_id,
            "requested_patch": deepcopy(geometry_patch),
            "validation": report,
            "resolution": "edit the Struct as a unit or explicitly recompose/dissolve it",
        }
    obj.setdefault("revision_provenance", []).append({"operation": "guarded-member-geometry-edit", "struct": captured.get("id")})
    return trial, {
        "status": "applied",
        "object": object_id,
        "before": before,
        "after": deepcopy(obj["geometry"]),
        "validation": report,
    }
