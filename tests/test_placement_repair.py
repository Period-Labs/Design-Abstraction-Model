from copy import deepcopy

from dam_experiment.placement_repair import repair_text_placement


def model():
    return {
        "canvas": {"width": 400, "height": 400},
        "objects": [
            {
                "id": "hero", "type": "image", "semantic_role": "primary-visual",
                "asset": "portrait.jpg", "geometry": {"x": 0, "y": 0, "width": 400, "height": 400},
            },
            {
                "id": "headline", "type": "text", "semantic_role": "headline", "content": "SUMMER EVENT",
                "geometry": {"x": 220, "y": 40, "width": 160, "height": 80},
                "typography": {"font_size": 42, "weight": 700},
                "render_style": {"overlay": True},
            },
        ],
    }


def visual_plan():
    return {
        "asset_brief": {"status": "provided", "slot": "primary-visual"},
        "binding": {"status": "bound-user-asset", "asset": "portrait.jpg"},
        "pattern_requirements": {
            "evaluation_needed": ["overlay-legibility", "crop-suitability", "subject-occlusion"]
        },
    }


def semantic_evidence():
    return {
        "semantic_evidence_version": "0.1-experimental",
        "provider": "fixture",
        "regions": [
            {
                "id": "face-1", "label": "face", "importance": 1.0, "confidence": 1.0,
                "box": {"x": 0.55, "y": 0.10, "width": 0.35, "height": 0.25},
            }
        ],
    }


def candidates():
    return {
        "candidates": [
            {
                "column": 0, "row": 0,
                "box": {"x": 0.0, "y": 0.0, "width": 0.25, "height": 0.25},
                "comparison_score": 0.92,
            }
        ]
    }


def test_repair_moves_headline_only_when_semantic_risk_decreases():
    original = model()
    result = repair_text_placement(
        original, visual_plan(), candidates(), semantic_evidence=semantic_evidence()
    )
    assert result["applied"] is True
    assert result["baseline"]["placement_risk_score"] > result["final_evaluation"]["placement_risk_score"]
    before = original["objects"][1]
    after = result["model"]["objects"][1]
    assert (after["geometry"]["x"], after["geometry"]["y"]) != (before["geometry"]["x"], before["geometry"]["y"])
    assert after["content"] == before["content"]
    assert after["typography"] == before["typography"]
    assert result["model"]["objects"][0]["asset"] == original["objects"][0]["asset"]
    assert original == model()


def test_repair_does_not_move_when_baseline_has_no_placement_risk():
    safe = model()
    safe["objects"][1]["geometry"]["x"] = 0
    safe["objects"][1]["geometry"]["y"] = 0
    snapshot = deepcopy(safe)
    result = repair_text_placement(
        safe, visual_plan(), candidates(), semantic_evidence=semantic_evidence()
    )
    assert result["applied"] is False
    assert result["model"] == snapshot
