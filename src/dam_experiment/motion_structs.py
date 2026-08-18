from __future__ import annotations
from copy import deepcopy
from typing import Any


def _items(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {item["id"]: item for item in model.get("timeline", []) if item.get("id")}


def capture_motion_struct(model: dict[str, Any], struct: dict[str, Any]) -> dict[str, Any]:
    items = _items(model)
    members = list(struct.get("members", []))
    anchor_id = struct.get("anchor") or (members[0] if members else None)
    if not anchor_id or anchor_id not in items:
        raise ValueError("motion struct anchor must reference an existing timeline item")
    anchor = items[anchor_id]
    astart = float(anchor.get("start", 0.0))
    captured = []
    for mid in members:
        if mid not in items:
            raise ValueError(f"missing timeline member: {mid}")
        item = items[mid]
        captured.append({
            "id": mid,
            "start_offset": round(float(item.get("start", 0.0)) - astart, 6),
            "duration": float(item.get("duration", 0.0)),
            "track": item.get("track"),
            "spatial": deepcopy(item.get("spatial")),
            "style": deepcopy(item.get("style")),
            "role": item.get("semantic_role"),
        })
    return {
        "id": struct.get("id"),
        "kind": "motion-struct",
        "anchor": anchor_id,
        "members": members,
        "captured_timeline": captured,
        "preserved_relations": struct.get("preserved_relations", [
            "temporal-offset", "duration", "member-order", "spatial-treatment"
        ]),
    }


def move_motion_struct(model: dict[str, Any], captured: dict[str, Any], *, anchor_start: float) -> tuple[dict[str, Any], dict[str, Any]]:
    revised = deepcopy(model)
    items = _items(revised)
    before = {}
    after = {}
    for member in captured.get("captured_timeline", []):
        mid = member["id"]
        if mid not in items:
            return deepcopy(model), {"status": "not-applicable", "reason": f"missing-member:{mid}"}
        item = items[mid]
        before[mid] = {"start": item.get("start"), "duration": item.get("duration")}
        item["start"] = round(float(anchor_start) + float(member["start_offset"]), 6)
        item["duration"] = member["duration"]
        item.setdefault("revision_provenance", []).append({
            "operation": "move-motion-struct",
            "struct": captured.get("id"),
        })
        after[mid] = {"start": item.get("start"), "duration": item.get("duration")}
    return revised, {
        "status": "applied",
        "operation": "move-motion-struct",
        "struct": captured.get("id"),
        "before": before,
        "after": after,
    }


def validate_motion_struct_preservation(before_model: dict[str, Any], after_model: dict[str, Any], captured: dict[str, Any], tolerance: float = 1e-6) -> dict[str, Any]:
    before = _items(before_model)
    after = _items(after_model)
    anchor = captured["anchor"]
    failures = []
    if anchor not in before or anchor not in after:
        return {"satisfied": False, "failures": [{"type": "missing-anchor", "member": anchor}]}
    b_anchor_start = float(before[anchor].get("start", 0.0))
    a_anchor_start = float(after[anchor].get("start", 0.0))

    for member in captured.get("captured_timeline", []):
        mid = member["id"]
        if mid not in before or mid not in after:
            failures.append({"type": "missing-member", "member": mid})
            continue
        b = before[mid]
        a = after[mid]
        b_offset = float(b.get("start", 0.0)) - b_anchor_start
        a_offset = float(a.get("start", 0.0)) - a_anchor_start
        if abs(b_offset - a_offset) > tolerance:
            failures.append({"type": "temporal-offset", "member": mid, "before": b_offset, "after": a_offset})
        if abs(float(b.get("duration", 0.0)) - float(a.get("duration", 0.0))) > tolerance:
            failures.append({"type": "duration", "member": mid})
        if b.get("track") != a.get("track"):
            failures.append({"type": "track", "member": mid})
        if b.get("spatial") != a.get("spatial"):
            failures.append({"type": "spatial-treatment", "member": mid})
        if b.get("style") != a.get("style"):
            failures.append({"type": "style", "member": mid})
        if b.get("semantic_role") != a.get("semantic_role"):
            failures.append({"type": "semantic-role", "member": mid})

    return {"satisfied": not failures, "failures": failures}


def guarded_motion_member_edit(model: dict[str, Any], captured: dict[str, Any], member_id: str, patch: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    if member_id not in set(captured.get("members", [])):
        return deepcopy(model), {"status": "not-applicable", "reason": "member-not-in-struct"}
    trial = deepcopy(model)
    item = _items(trial).get(member_id)
    if not item:
        return deepcopy(model), {"status": "not-applicable", "reason": "missing-member"}
    for key in ("start", "duration", "track", "spatial", "style"):
        if key in patch:
            item[key] = deepcopy(patch[key])
    report = validate_motion_struct_preservation(model, trial, captured)
    if not report["satisfied"]:
        return deepcopy(model), {
            "status": "rejected",
            "reason": "motion-struct-invariant-violation",
            "validation": report,
            "resolution": "edit the motion Struct as a unit or explicitly recompose/dissolve it",
        }
    return trial, {"status": "applied", "validation": report}
