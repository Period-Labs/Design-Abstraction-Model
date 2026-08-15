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


def build_image_analysis_request(model: dict[str, Any]) -> dict[str, Any]:
    """Translate candidate geometry into provider-neutral pixel analysis inputs.

    v0.1 assumes direct image-to-region mapping. A future crop/fit transform must
    replace this approximation before pixel boxes can be considered exact.
    """
    objects = {o.get("id"): o for o in model.get("objects", []) if o.get("id")}
    hero = objects.get("hero") or next((o for o in model.get("objects", []) if o.get("semantic_role") == "primary-visual"), None)
    if not hero:
        return {"target_aspect_ratio": None, "overlay_regions": [], "status": "no-primary-visual-object"}

    hg = hero.get("geometry", {})
    hw, hh = float(hg.get("width", 0)), float(hg.get("height", 0))
    target_ratio = hw / hh if hw > 0 and hh > 0 else None
    regions = []

    if hw > 0 and hh > 0:
        for obj in model.get("objects", []):
            if obj.get("type") != "text" or not obj.get("render_style", {}).get("overlay"):
                continue
            g = obj.get("geometry", {})
            left = max(float(g.get("x", 0)), float(hg.get("x", 0)))
            top = max(float(g.get("y", 0)), float(hg.get("y", 0)))
            right = min(float(g.get("x", 0)) + float(g.get("width", 0)), float(hg.get("x", 0)) + hw)
            bottom = min(float(g.get("y", 0)) + float(g.get("height", 0)), float(hg.get("y", 0)) + hh)
            if right <= left or bottom <= top:
                continue
            regions.append({
                "id": obj.get("id"),
                "x": round((left - float(hg.get("x", 0))) / hw, 6),
                "y": round((top - float(hg.get("y", 0))) / hh, 6),
                "width": round((right - left) / hw, 6),
                "height": round((bottom - top) / hh, 6),
            })

    return {
        "target_aspect_ratio": round(target_ratio, 6) if target_ratio else None,
        "overlay_regions": regions,
        "status": "ready",
        "assumption": "direct image-to-target-region mapping; cover-crop transform not yet modeled",
    }


def critique_visual_plan(visual_plan: dict[str, Any], evidence: dict[str, Any] | None = None) -> dict[str, Any]:
    """Report blockers, measured visual evidence, and true unknowns separately."""
    asset_brief = visual_plan.get("asset_brief", {})
    binding = visual_plan.get("binding", {})
    pattern_req = visual_plan.get("pattern_requirements", {})
    blockers: list[dict[str, Any]] = []
    unknowns: list[dict[str, Any]] = []
    observations: list[dict[str, Any]] = []
    risks: list[dict[str, Any]] = []

    if asset_brief.get("status") == "required" and binding.get("status") == "unbound":
        blockers.append({"type": "asset-required", "slot": asset_brief.get("slot"), "resolution": "bind user asset, stock result, or generated asset"})

    requested_axes = pattern_req.get("evaluation_needed", [])
    if binding.get("status") == "unbound":
        unknowns.append({"type": "asset-suitability", "status": "cannot-evaluate-before-binding"})
    elif not evidence:
        for axis in requested_axes:
            unknowns.append({"type": axis, "status": "requires-asset-evaluation"})
    else:
        crop = evidence.get("crop", {})
        if "crop-suitability" in requested_axes:
            retained = crop.get("retained_fraction")
            if retained is None:
                unknowns.append({"type": "crop-suitability", "status": "target-aspect-ratio-not-provided"})
            else:
                observations.append({"type": "crop-suitability", "retained_fraction": retained, "crop_required_fraction": crop.get("crop_required_fraction")})
                if retained < 0.65:
                    risks.append({"type": "crop-suitability", "status": "risk", "reason": "more than 35% of one source dimension is discarded by aspect-ratio crop", "retained_fraction": retained})

        if "overlay-legibility" in requested_axes:
            regions = evidence.get("overlay_regions", [])
            if not regions:
                unknowns.append({"type": "overlay-legibility", "status": "overlay-region-not-analyzed"})
            for region in regions:
                best_contrast = max(float(region.get("white_text_contrast", 0)), float(region.get("black_text_contrast", 0)))
                observations.append({
                    "type": "overlay-legibility",
                    "region": region.get("id"),
                    "best_contrast_ratio": round(best_contrast, 3),
                    "recommended_text_tone": region.get("recommended_text_tone"),
                    "negative_space_score": region.get("negative_space_score"),
                })
                if best_contrast < 4.5:
                    risks.append({"type": "overlay-legibility", "status": "risk", "region": region.get("id"), "reason": "regional mean contrast is below the current 4.5 diagnostic threshold"})
                if float(region.get("negative_space_score", 0)) < 0.45:
                    risks.append({"type": "overlay-complexity", "status": "risk", "region": region.get("id"), "reason": "text region has high local luminance variation/edge energy"})

        for axis in requested_axes:
            if axis in {"subject-occlusion", "visual-focus", "visual-balance-with-text-column"}:
                unknowns.append({"type": axis, "status": "requires-semantic-or-composition-analysis"})

    return {
        "ready_for_visual_validation": not blockers,
        "blockers": blockers,
        "observations": observations,
        "risks": risks,
        "unknowns": unknowns,
        "evidence_version": evidence.get("analyzer_version") if evidence else None,
        "policy": "measured pixel evidence may resolve pixel questions; semantic questions remain explicitly unknown",
    }
