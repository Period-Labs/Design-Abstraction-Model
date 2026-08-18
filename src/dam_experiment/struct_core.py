from __future__ import annotations

from copy import deepcopy
from typing import Any, Protocol


class StructRelationAdapter(Protocol):
    """Medium-specific relation semantics for the medium-neutral Struct core."""

    medium: str

    def capture(self, model: dict[str, Any], struct: dict[str, Any], leaf_ids: list[str]) -> dict[str, Any]: ...

    def transform(
        self,
        model: dict[str, Any],
        captured: dict[str, Any],
        request: dict[str, Any],
    ) -> tuple[dict[str, Any], dict[str, Any]]: ...

    def validate(
        self,
        before_model: dict[str, Any],
        after_model: dict[str, Any],
        captured: dict[str, Any],
    ) -> dict[str, Any]: ...


def _struct_map(model: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {s["id"]: s for s in model.get("structs", []) if s.get("id")}


def resolve_struct_leaves(model: dict[str, Any], struct_id: str) -> list[str]:
    """Resolve nested Struct members to ordered leaf Object ids.

    Cycles and missing Struct references are rejected at the Core boundary.
    """
    structs = _struct_map(model)
    if struct_id not in structs:
        raise ValueError(f"unknown struct: {struct_id}")

    leaves: list[str] = []
    visiting: set[str] = set()

    def walk(sid: str) -> None:
        if sid in visiting:
            raise ValueError(f"struct cycle detected: {sid}")
        visiting.add(sid)
        struct = structs[sid]
        for member in struct.get("members", []):
            if isinstance(member, str):
                leaves.append(member)
            elif isinstance(member, dict) and isinstance(member.get("struct"), str):
                child = member["struct"]
                if child not in structs:
                    raise ValueError(f"unknown child struct: {child}")
                walk(child)
            else:
                raise ValueError(f"invalid struct member in {sid}: {member!r}")
        visiting.remove(sid)

    walk(struct_id)
    # Preserve declaration order while preventing the same Object from being
    # transformed twice through overlapping nested references.
    return list(dict.fromkeys(leaves))


def capture_struct_core(
    model: dict[str, Any],
    struct_id: str,
    adapter: StructRelationAdapter,
) -> dict[str, Any]:
    structs = _struct_map(model)
    if struct_id not in structs:
        raise ValueError(f"unknown struct: {struct_id}")
    struct = deepcopy(structs[struct_id])
    leaves = resolve_struct_leaves(model, struct_id)
    evidence = adapter.capture(model, struct, leaves)
    return {
        "contract_version": "0.1",
        "kind": "struct-capture",
        "struct": struct,
        "struct_id": struct_id,
        "medium": adapter.medium,
        "leaf_members": leaves,
        "relation_evidence": evidence,
    }


def transform_struct_core(
    model: dict[str, Any],
    captured: dict[str, Any],
    adapter: StructRelationAdapter,
    request: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any]]:
    if captured.get("medium") != adapter.medium:
        return deepcopy(model), {
            "status": "rejected",
            "reason": "relation-adapter-medium-mismatch",
            "captured_medium": captured.get("medium"),
            "adapter_medium": adapter.medium,
        }

    trial, trace = adapter.transform(model, captured, request)
    if trace.get("status") != "applied":
        return deepcopy(model), trace

    validation = adapter.validate(model, trial, captured)
    if not validation.get("satisfied", False):
        return deepcopy(model), {
            "status": "rejected",
            "reason": "struct-invariant-violation",
            "struct": captured.get("struct_id"),
            "medium": adapter.medium,
            "request": deepcopy(request),
            "validation": validation,
            "adapter_trace": trace,
        }

    return trial, {
        "status": "applied",
        "operation": "transform-struct-core",
        "struct": captured.get("struct_id"),
        "medium": adapter.medium,
        "request": deepcopy(request),
        "validation": validation,
        "adapter_trace": trace,
    }


def validate_struct_core(
    before_model: dict[str, Any],
    after_model: dict[str, Any],
    captured: dict[str, Any],
    adapter: StructRelationAdapter,
) -> dict[str, Any]:
    if captured.get("medium") != adapter.medium:
        return {
            "satisfied": False,
            "failures": [{
                "type": "relation-adapter-medium-mismatch",
                "captured_medium": captured.get("medium"),
                "adapter_medium": adapter.medium,
            }],
        }
    return adapter.validate(before_model, after_model, captured)
