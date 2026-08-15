from dam_experiment.visual import build_asset_brief, build_visual_plan, critique_visual_plan


def content_model(status="required-but-missing", value=None):
    return {
        "audience": ["young-adults"],
        "assets": [
            {
                "id": "primary-visual",
                "semantic_role": "primary-visual",
                "kind": "image",
                "status": status,
                "value": value,
                "provenance": {"source": "user" if value else "requirement"},
            }
        ],
    }


def brief():
    return {
        "intent": ["increase-primary-visual-focus", "increase-first-impression-impact"],
        "art_direction_cues": ["poster-like", "bold"],
    }


def test_missing_asset_creates_provider_agnostic_brief():
    result = build_asset_brief(brief(), content_model())
    assert result["status"] == "required"
    assert "strong-primary-subject" in result["requirements"]
    assert set(result["provider_options"]) == {"user-provided", "stock-search", "image-generation"}
    assert result["source_asset"] is None


def test_overlay_adds_composition_specific_visual_requirements():
    result = build_visual_plan(brief(), content_model(), "poster-visual-overlay")
    req = result["pattern_requirements"]["requirements"]
    assert "supports-text-overlay" in req
    assert "usable-contrast-or-negative-space-for-headline" in req
    assert result["binding"]["status"] == "unbound"


def test_provided_asset_remains_bound_without_replacing_source():
    result = build_visual_plan(brief(), content_model("provided", "assets/beer.jpg"), "editorial")
    assert result["asset_brief"]["status"] == "provided"
    assert result["binding"]["status"] == "bound-user-asset"
    assert result["binding"]["asset"] == "assets/beer.jpg"


def test_missing_required_visual_is_explicit_blocker():
    plan = build_visual_plan(brief(), content_model(), "poster-visual-overlay")
    critique = critique_visual_plan(plan)
    assert critique["ready_for_visual_validation"] is False
    assert critique["blockers"][0]["type"] == "asset-required"


def test_bound_visual_moves_to_evidence_dependent_unknowns():
    plan = build_visual_plan(brief(), content_model("provided", "assets/beer.jpg"), "poster-visual-overlay")
    critique = critique_visual_plan(plan)
    assert critique["ready_for_visual_validation"] is True
    assert any(x["type"] == "overlay-legibility" for x in critique["unknowns"])
