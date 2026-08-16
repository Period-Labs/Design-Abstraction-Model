from copy import deepcopy

from dam_experiment.group_placement_repair import apply_overlay_group_placement, repair_overlay_group_placement


def model():
    return {
        "objects": [
            {"id": "hero", "type": "image", "semantic_role": "primary-visual", "asset": "photo.jpg", "geometry": {"x": 0, "y": 0, "width": 800, "height": 800}},
            {"id": "headline", "type": "text", "content": "夏のビール祭り", "geometry": {"x": 420, "y": 80, "width": 300, "height": 100}, "typography": {"font_size": 60}, "render_style": {"overlay": True}},
            {"id": "date", "type": "text", "content": "8.29 SAT", "geometry": {"x": 430, "y": 200, "width": 220, "height": 48}, "typography": {"font_size": 28}, "render_style": {"overlay": True}},
        ]
    }


def semantic():
    return {
        "semantic_evidence_version": "0.1-experimental",
        "provider": "fixture",
        "regions": [
            {"id": "face", "label": "face", "importance": 1.0, "confidence": 1.0, "box": {"x": 0.48, "y": 0.05, "width": 0.42, "height": 0.30}}
        ],
    }


def candidates():
    return {"candidates": [
        {"column": 0, "row": 0, "box": {"x": 0.0, "y": 0.0, "width": 0.5, "height": 0.5}, "comparison_score": 0.9},
        {"column": 1, "row": 0, "box": {"x": 0.5, "y": 0.0, "width": 0.5, "height": 0.5}, "comparison_score": 0.8},
    ]}


def plan():
    return {
        "asset_brief": {"status": "provided"},
        "binding": {"status": "bound-user-asset", "asset": "photo.jpg"},
        "pattern_requirements": {"evaluation_needed": ["subject-occlusion"]},
    }


def test_group_translation_preserves_internal_offsets_and_content():
    src = model(); original = deepcopy(src)
    revised, trace = apply_overlay_group_placement(src, candidates()["candidates"][0])
    assert trace["status"] == "applied"
    assert trace["invariants"]["relative_offsets_preserved"] is True
    assert revised["objects"][1]["content"] == original["objects"][1]["content"]
    assert revised["objects"][2]["content"] == original["objects"][2]["content"]
    assert revised["objects"][1]["typography"] == original["objects"][1]["typography"]
    assert revised["objects"][2]["typography"] == original["objects"][2]["typography"]
    assert src == original


def test_group_repair_moves_both_members_when_risk_improves():
    src = model()
    result = repair_overlay_group_placement(src, plan(), candidates(), semantic_evidence=semantic())
    assert result["applied"] is True
    moved = result["model"]
    h = next(o for o in moved["objects"] if o["id"] == "headline")
    d = next(o for o in moved["objects"] if o["id"] == "date")
    assert h["geometry"]["x"] < 420
    assert d["geometry"]["x"] < 430
    assert round(d["geometry"]["x"] - h["geometry"]["x"], 6) == 10
    assert round(d["geometry"]["y"] - h["geometry"]["y"], 6) == 120


def test_group_repair_keeps_original_when_no_risk_reduction():
    src = model()
    safe_semantic = {
        "semantic_evidence_version": "0.1-experimental",
        "provider": "fixture",
        "regions": [{"id":"face","label":"face","importance":1.0,"confidence":1.0,"box":{"x":0.0,"y":0.65,"width":0.2,"height":0.2}}],
    }
    result = repair_overlay_group_placement(src, plan(), candidates(), semantic_evidence=safe_semantic)
    assert result["applied"] is False
    assert result["model"] == src
