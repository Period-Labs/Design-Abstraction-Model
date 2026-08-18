from copy import deepcopy

from dam_experiment.search import bounded_search


def fixture():
    return {
        "canvas": {"width": 794, "height": 1123},
        "objects": [
            {"id": "headline", "type": "text", "semantic_role": "headline", "visual_prominence": 0.95,
             "geometry": {"x": 72, "y": 78, "width": 650, "height": 120}},
            {"id": "date", "type": "text", "semantic_role": "event-date", "visual_prominence": 0.72,
             "geometry": {"x": 76, "y": 215, "width": 380, "height": 50}},
            {"id": "hero", "type": "image", "semantic_role": "primary-visual", "visual_prominence": 0.90,
             "asset": "beer.jpg", "geometry": {"x": 72, "y": 300, "width": 650, "height": 470}},
            {"id": "body", "type": "text", "semantic_role": "description", "visual_prominence": 0.48,
             "geometry": {"x": 84, "y": 810, "width": 620, "height": 110}},
            {"id": "venue", "type": "text", "semantic_role": "venue", "visual_prominence": 0.58,
             "geometry": {"x": 84, "y": 955, "width": 620, "height": 60}},
        ],
        "relations": [],
    }


def test_bounded_search_can_select_multi_operation_candidate():
    model = fixture()
    original = deepcopy(model)
    operations = [
        {"operation": "increase-primary-visual", "factor": 1.04},
        {"operation": "reduce-secondary-prominence", "delta": 0.08},
    ]
    result = bounded_search(model, operations, "primary-visual-focus", max_depth=2, beam_width=4)
    assert result["winner"] is not None
    assert result["trials_evaluated"] == 3
    assert result["winner"]["score"]["comparison_score"] >= result["baseline"]["comparison_score"]
    assert model == original


def test_bounded_search_respects_hard_validation_gate():
    model = fixture()
    operations = [{"operation": "increase-primary-visual", "factor": 4.0}]
    result = bounded_search(model, operations, "primary-visual-focus", max_depth=1)
    # Engine may cap the requested state to a valid applied state; whichever
    # survives must be hard-valid.
    if result["winner"]:
        assert result["winner"]["score"]["hard_valid"] == 1.0
