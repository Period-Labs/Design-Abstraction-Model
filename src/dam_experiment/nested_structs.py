from __future__ import annotations
from copy import deepcopy
from typing import Any

from .structs import capture_struct, move_struct, validate_struct_preservation


def _objects(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {o["id"]: o for o in model.get("objects", []) if o.get("id")}


def _struct_map(structs: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {s["id"]: s for s in structs if s.get("id")}


def resolve_struct_leaves(struct_id: str, structs: list[dict[str, Any]]) -> list[str]:
    """Resolve nested Struct references into leaf Object ids.

    Nested Struct members may use {"struct": "child-id"}. Plain strings remain
    Object ids. Cycles are rejected explicitly.
    """
    by_id = _struct_map(structs)
    seen: set[str] = set()

    def visit(sid: str, stack: tuple[str, ...]) -> list[str]:
        if sid in stack:
            raise ValueError(f"nested struct cycle: {' -> '.join(stack + (sid,))}")
        struct = by_id.get(sid)
        if not struct:
            raise ValueError(f"unknown struct: {sid}")
        leaves: list[str] = []
        for member in struct.get("members", []):
            if isinstance(member, str):
                leaves.append(member)
            elif isinstance(member, dict) and member.get("struct"):
                leaves.extend(visit(member["struct"], stack + (sid,)))
            else:
                raise ValueError(f"unsupported nested struct member in {sid}: {member!r}")
        return leaves

    result = visit(struct_id, ())
    deduped = []
    for oid in result:
        if oid not in seen:
            deduped.append(oid)
            seen.add(oid)
    return deduped


def materialize_struct(struct_id: str, structs: list[dict[str, Any]]) -> dict[str, Any]:
    """Convert a nested Struct into the flat leaf Struct contract used by v0.1 geometry operations."""
    by_id = _struct_map(structs)
    struct = deepcopy(by_id[struct_id])
    leaves = resolve_struct_leaves(struct_id, structs)
    anchor = struct.get("anchor")
    if isinstance(anchor, dict) and anchor.get("struct"):
        child = by_id[anchor["struct"]]
        anchor = child.get("anchor") or resolve_struct_leaves(child["id"], structs)[0]
    if not isinstance(anchor, str):
        anchor = leaves[0] if leaves else None
    return {
        "id": struct["id"],
        "kind": "struct",
        "members": leaves,
        "anchor": anchor,
        "preserved_relations": struct.get("preserved_relations", ["relative-position", "member-size"]),
        "nested_members": deepcopy(struct.get("members", [])),
    }


def capture_nested_struct(model: dict[str, Any], struct_id: str, structs: list[dict[str, Any]]) -> dict[str, Any]:
    flat = materialize_struct(struct_id, structs)
    captured = capture_struct(model, flat)
    captured["nested_members"] = flat.get("nested_members", [])
    captured["hierarchy"] = {s["id"]: deepcopy(s.get("members", [])) for s in structs}
    return captured


def move_nested_struct(
    model: dict[str, Any],
    struct_id: str,
    structs: list[dict[str, Any]],
    *,
    anchor_x: float,
    anchor_y: float,
) -> tuple[dict[str, Any], dict[str, Any]]:
    captured = capture_nested_struct(model, struct_id, structs)
    revised, trace = move_struct(model, captured, anchor_x=anchor_x, anchor_y=anchor_y)
    trace["nested"] = True
    trace["leaf_members"] = list(captured.get("members", []))
    return revised, trace


def validate_nested_preservation(
    before_model: dict[str, Any],
    after_model: dict[str, Any],
    struct_id: str,
    structs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Validate the parent Struct and every nested child Struct independently."""
    reports = []
    target_ids: list[str] = []

    def collect(sid: str) -> None:
        if sid in target_ids:
            return
        target_ids.append(sid)
        struct = _struct_map(structs)[sid]
        for member in struct.get("members", []):
            if isinstance(member, dict) and member.get("struct"):
                collect(member["struct"])

    collect(struct_id)
    for sid in target_ids:
        captured = capture_nested_struct(before_model, sid, structs)
        reports.append({"struct": sid, **validate_struct_preservation(before_model, after_model, captured)})
    return {"satisfied": all(r["satisfied"] for r in reports), "reports": reports}


def move_child_struct_with_parent_guard(
    model: dict[str, Any],
    parent_struct_id: str,
    child_struct_id: str,
    structs: list[dict[str, Any]],
    *,
    anchor_x: float,
    anchor_y: float,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Move one child Struct only if the parent Struct's executable invariants still hold."""
    parent_before = capture_nested_struct(model, parent_struct_id, structs)
    child = capture_nested_struct(model, child_struct_id, structs)
    trial, child_trace = move_struct(model, child, anchor_x=anchor_x, anchor_y=anchor_y)
    parent_report = validate_struct_preservation(model, trial, parent_before)
    if not parent_report["satisfied"]:
        return deepcopy(model), {
            "status": "rejected",
            "reason": "parent-struct-invariant-violation",
            "parent_struct": parent_struct_id,
            "child_struct": child_struct_id,
            "child_trace": child_trace,
            "parent_validation": parent_report,
            "resolution": "recompose the parent Struct or perform a parent-level transform",
        }
    return trial, {
        "status": "applied",
        "parent_struct": parent_struct_id,
        "child_struct": child_struct_id,
        "child_trace": child_trace,
        "parent_validation": parent_report,
    }
