from __future__ import annotations
from copy import deepcopy
from typing import Any


def _nodes(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {n["id"]: n for n in model.get("nodes", []) if n.get("id")}


def capture_html_struct(model: dict[str, Any], struct: dict[str, Any]) -> dict[str, Any]:
    nodes = _nodes(model)
    members = list(struct.get("members", []))
    if not members:
        raise ValueError("struct requires members")
    for member in members:
        if member not in nodes:
            raise ValueError(f"missing member: {member}")
    parent_ids = {nodes[m].get("parent") for m in members}
    if len(parent_ids) != 1:
        raise ValueError("v0.1 html struct members must share one parent")
    parent = next(iter(parent_ids))
    order = [n["id"] for n in model.get("nodes", []) if n.get("parent") == parent]
    member_order = [oid for oid in order if oid in members]
    style_snapshot = {
        oid: deepcopy(nodes[oid].get("style", {}))
        for oid in members
    }
    return {
        "id": struct.get("id"),
        "kind": "struct",
        "medium": "html-ui",
        "members": members,
        "parent": parent,
        "member_order": member_order,
        "style_snapshot": style_snapshot,
        "preserved_relations": struct.get("preserved_relations", ["member-order", "member-style"]),
    }


def move_html_struct(model: dict[str, Any], captured: dict[str, Any], *, target_parent: str) -> tuple[dict[str, Any], dict[str, Any]]:
    revised = deepcopy(model)
    nodes = _nodes(revised)
    if target_parent not in nodes:
        return revised, {"status": "not-applicable", "reason": "target-parent-missing"}

    before = {oid: nodes[oid].get("parent") for oid in captured.get("members", [])}
    for oid in captured.get("members", []):
        if oid not in nodes:
            return deepcopy(model), {"status": "not-applicable", "reason": f"missing-member:{oid}"}
        nodes[oid]["parent"] = target_parent
        nodes[oid].setdefault("revision_provenance", []).append({
            "operation": "move-html-struct",
            "struct": captured.get("id"),
            "target_parent": target_parent,
        })

    return revised, {
        "status": "applied",
        "operation": "move-html-struct",
        "struct": captured.get("id"),
        "before_parent": before,
        "after_parent": target_parent,
    }


def validate_html_struct_preservation(before_model: dict[str, Any], after_model: dict[str, Any], captured: dict[str, Any]) -> dict[str, Any]:
    before = _nodes(before_model)
    after = _nodes(after_model)
    failures = []

    expected_order = captured.get("member_order", [])
    target_parents = {after[m].get("parent") for m in captured.get("members", []) if m in after}
    if len(target_parents) != 1:
        failures.append({"type": "common-parent"})
    else:
        parent = next(iter(target_parents))
        actual_order = [n["id"] for n in after_model.get("nodes", []) if n.get("parent") == parent and n.get("id") in captured.get("members", [])]
        if actual_order != expected_order:
            failures.append({"type": "member-order", "expected": expected_order, "actual": actual_order})

    for oid in captured.get("members", []):
        if oid not in before or oid not in after:
            failures.append({"type": "missing-member", "member": oid})
            continue
        if after[oid].get("style", {}) != captured.get("style_snapshot", {}).get(oid, {}):
            failures.append({"type": "member-style", "member": oid})
        for key in ("content", "asset", "semantic_role"):
            if before[oid].get(key) != after[oid].get(key):
                failures.append({"type": f"member-{key}", "member": oid})

    return {"satisfied": not failures, "failures": failures}
