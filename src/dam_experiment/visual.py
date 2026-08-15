from __future__ import annotations
from typing import Any


def _primary_asset(content_model: dict[str, Any]) -> dict[str, Any] | None:
    return next((a for a in content_model.get("assets", []) if a.get("semantic_role") == "primary-visual"), None)


def build_asset_brief(brief: dict[str, Any], content_model: dict[str, Any]) -> dict[str, Any]:
    asset = _primary_asset(content_model) or {}
    audience = content_model.get("audience", [])
    art = brief.get("art_direction_cues", [])
    intents = brief.get("intent", [])
    status = asset.get("status", "optional")
    supplied = status == "provided"
    source_value = asset.get("value") if supplied else None

    requirements = ["support-primary-visual-role"]
    if "increase-primary-visual-focus" in intents:
        requirements.append("strong-primary-subject")
    if "increase-first-impression-impact" in intents:
        requirements.append("high-immediate-visual-impact")
    if "integrate-message-and-primary-visual" in intents:
        requirements.append("support-message-visual-integration")

    return {
        "asset_brief_version": "0.1-experimental",
        "slot": "primary-visual",
        "status": "provided" if supplied else ("required" if status == "required-but-missing" else "optional"),
        "source_asset": source_value,
        "role": "primary-visual",
        "audience": audience,
        "art_direction_cues": art,
        "intent": intents,
        "requirements": list(dict.fromkeys(requirements)),
        "provider_options": ["user-provided", "stock-search", "image-generation"],
        "unknowns": [] if supplied else [
            "exact subject/content of the visual",
            "rights/licensing source",
            "pixel/color characteristics used for overlay legibility evaluation",
        ],
        "provenance": asset.get("provenance", {"source": "requirement"}),
        "policy": "describe the needed visual without inventing factual content or binding to a provider",
    }


def pattern_visual_requirements(pattern_id: str) -> dict[str, Any]:
    common = {"pattern_id": pattern_id, "slot": "primary-visual"}
    if pattern_id == "poster-visual-overlay":
        return {**common, "requirements": ["supports-text-overlay", "usable-contrast-or-negative-space-for-headline", "crop-tolerant-to-large-background-region", "subject-remains-legible-under-overlay"], "evaluation_needed": ["overlay-legibility", "crop-suitability", "subject-occlusion"]}
    if pattern_id == "hero-dominant":
        return {**common, "requirements": ["strong-independent-hero", "crop-tolerant-to-large-hero-region", "does-not-require-text-overlay"], "evaluation_needed": ["crop-suitability", "visual-focus"]}
    if pattern_id == "editorial":
        return {**common, "requirements": ["works-in-independent-image-region", "supports-structured-information-layout", "crop-tolerant-to-column-region"], "evaluation_needed": ["crop-suitability", "visual-balance-with-text-column"]}
    return {**common, "requirements": [], "evaluation_needed": []}


def build_visual_plan(brief: dict[str, Any], content_model: dict[str, Any], pattern_id: str) -> dict[str, Any]:
    asset = _primary_asset(content_model) or {}
    return {
        "asset_brief": build_asset_brief(brief, content_model),
        "pattern_requirements": pattern_visual_requirements(pattern_id),
        "binding": {
            "provider": "user-provided" if asset.get("value") else None,
            "asset": asset.get("value"),
            "status": "unbound" if not asset.get("value") else "bound-user-asset",
        },
    }


def critique_visual_plan(visual_plan: dict[str, Any]) -> dict[str, Any]:
    """Report blockers and unresolved evidence without inventing visual facts."""
    asset_brief = visual_plan.get("asset_brief", {})
    binding = visual_plan.get("binding", {})
    pattern_req = visual_plan.get("pattern_requirements", {})
    blockers = []
    unknowns = []

    if asset_brief.get("status") == "required" and binding.get("status") == "unbound":
        blockers.append({"type": "asset-required", "slot": asset_brief.get("slot"), "resolution": "bind user asset, stock result, or generated asset"})

    if binding.get("status") != "unbound":
        for axis in pattern_req.get("evaluation_needed", []):
            unknowns.append({"type": axis, "status": "requires-asset-evaluation"})
    else:
        unknowns.append({"type": "asset-suitability", "status": "cannot-evaluate-before-binding"})

    return {
        "ready_for_visual_validation": not blockers,
        "blockers": blockers,
        "unknowns": unknowns,
        "policy": "missing assets block asset-dependent validation; bound assets still require evidence-specific evaluation",
    }
