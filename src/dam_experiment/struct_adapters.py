from __future__ import annotations

from copy import deepcopy
from typing import Any

from .html_structs import capture_html_struct, move_html_struct, validate_html_struct_preservation
from .motion_structs import capture_motion_struct, move_motion_struct, validate_motion_struct_preservation
from .structs import capture_struct, move_struct, validate_struct_preservation


def _flat_struct(struct: dict[str, Any], leaf_ids: list[str]) -> dict[str, Any]:
    flattened = deepcopy(struct)
    flattened["members"] = list(leaf_ids)
    if isinstance(flattened.get("anchor"), dict):
        flattened.pop("anchor", None)
    if flattened.get("anchor") not in leaf_ids:
        flattened["anchor"] = leaf_ids[0] if leaf_ids else None
    return flattened


class PaperStructAdapter:
    medium = "paper-svg"

    def capture(self, model: dict[str, Any], struct: dict[str, Any], leaf_ids: list[str]) -> dict[str, Any]:
        return capture_struct(model, _flat_struct(struct, leaf_ids))

    def transform(self, model: dict[str, Any], captured: dict[str, Any], request: dict[str, Any]):
        evidence = captured["relation_evidence"]
        if request.get("operation") != "move" or "anchor_x" not in request or "anchor_y" not in request:
            return deepcopy(model), {"status": "not-applicable", "reason": "paper-adapter-requires-move-anchor-xy"}
        return move_struct(
            model,
            evidence,
            anchor_x=float(request["anchor_x"]),
            anchor_y=float(request["anchor_y"]),
        )

    def validate(self, before_model: dict[str, Any], after_model: dict[str, Any], captured: dict[str, Any]):
        return validate_struct_preservation(before_model, after_model, captured["relation_evidence"])


class HtmlStructAdapter:
    medium = "html-ui"

    def capture(self, model: dict[str, Any], struct: dict[str, Any], leaf_ids: list[str]) -> dict[str, Any]:
        return capture_html_struct(model, _flat_struct(struct, leaf_ids))

    def transform(self, model: dict[str, Any], captured: dict[str, Any], request: dict[str, Any]):
        evidence = captured["relation_evidence"]
        if request.get("operation") != "move" or not request.get("target_parent"):
            return deepcopy(model), {"status": "not-applicable", "reason": "html-adapter-requires-move-target-parent"}
        return move_html_struct(model, evidence, target_parent=request["target_parent"])

    def validate(self, before_model: dict[str, Any], after_model: dict[str, Any], captured: dict[str, Any]):
        return validate_html_struct_preservation(before_model, after_model, captured["relation_evidence"])


class MotionStructAdapter:
    medium = "motion-timeline"

    def capture(self, model: dict[str, Any], struct: dict[str, Any], leaf_ids: list[str]) -> dict[str, Any]:
        return capture_motion_struct(model, _flat_struct(struct, leaf_ids))

    def transform(self, model: dict[str, Any], captured: dict[str, Any], request: dict[str, Any]):
        evidence = captured["relation_evidence"]
        if request.get("operation") != "move" or "anchor_start" not in request:
            return deepcopy(model), {"status": "not-applicable", "reason": "motion-adapter-requires-move-anchor-start"}
        return move_motion_struct(model, evidence, anchor_start=float(request["anchor_start"]))

    def validate(self, before_model: dict[str, Any], after_model: dict[str, Any], captured: dict[str, Any]):
        return validate_motion_struct_preservation(before_model, after_model, captured["relation_evidence"])
