from dam_experiment.assets import AssetCandidate, UserAssetProvider, bind_asset, evaluate_metadata_suitability


def test_user_asset_provider_resolves_only_explicit_source():
    provider = UserAssetProvider()
    assert provider.resolve({"source_asset": None}) == []
    items = provider.resolve({"source_asset": "assets/beer.jpg"})
    assert len(items) == 1
    assert items[0].provider == "user-provided"
    assert items[0].uri == "assets/beer.jpg"


def test_metadata_evaluation_keeps_pixel_semantics_unknown():
    candidate = AssetCandidate("a", "user-provided", "a.jpg", width=1600, height=1200)
    plan = {"pattern_requirements": {"requirements": [
        "crop-tolerant-to-large-background-region",
        "supports-text-overlay",
        "usable-contrast-or-negative-space-for-headline",
    ]}}
    report = evaluate_metadata_suitability(candidate, plan)
    assert report["axes"]["background-crop-metadata"] == 1.0
    assert any("supports-text-overlay" in x for x in report["unknowns"])


def test_binding_records_provider_and_provenance():
    model = {"objects": [{"id": "hero", "type": "image", "asset": None}]}
    candidate = AssetCandidate("a", "user-provided", "a.jpg", provenance={"source": "user"})
    revised = bind_asset(model, candidate)
    hero = revised["objects"][0]
    assert hero["asset"] == "a.jpg"
    assert hero["asset_binding"]["provider"] == "user-provided"
    assert model["objects"][0]["asset"] is None
