from dam_experiment.structs import capture_struct, classify_struct_relations, move_struct


def fixture_with_relations():
    return {
        "canvas": {"width": 794, "height": 1123},
        "objects": [
            {"id": "photo", "type": "image", "geometry": {"x": 80, "y": 180, "width": 520, "height": 360}},
            {"id": "caption", "type": "text", "geometry": {"x": 80, "y": 558, "width": 520, "height": 42}},
            {"id": "footer", "type": "text", "geometry": {"x": 80, "y": 980, "width": 500, "height": 30}},
        ],
        "relations": [
            {"id": "photo-caption-gap", "type": "vertical-gap", "above": "photo", "below": "caption", "gap": 18, "min_gap": 12},
            {"id": "caption-footer-gap", "type": "vertical-gap", "above": "caption", "below": "footer", "gap": 40, "min_gap": 24},
            {"id": "footer-sequence", "type": "reading-sequence", "items": ["footer"]},
        ],
    }


def image_caption_struct():
    return {"id": "image-caption", "members": ["photo", "caption"], "anchor": "photo"}


def test_struct_relation_boundary_classifies_internal_external_and_unrelated():
    model = fixture_with_relations()
    boundary = classify_struct_relations(model, image_caption_struct())
    assert [r["id"] for r in boundary["internal"]] == ["photo-caption-gap"]
    assert [r["id"] for r in boundary["external"]] == ["caption-footer-gap"]
    assert [r["id"] for r in boundary["unrelated"]] == ["footer-sequence"]


def test_move_struct_reports_external_relations_for_re_evaluation():
    model = fixture_with_relations()
    captured = capture_struct(model, image_caption_struct())
    _, trace = move_struct(model, captured, anchor_x=160, anchor_y=240)
    assert [r["id"] for r in trace["internal_relations_preserved"]] == ["photo-caption-gap"]
    assert [r["id"] for r in trace["external_relations_require_review"]] == ["caption-footer-gap"]
