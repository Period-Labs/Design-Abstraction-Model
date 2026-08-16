from dam_experiment.structs import capture_struct, guarded_member_geometry_edit


def fixture():
    return {
        "objects": [
            {"id": "photo", "type": "image", "geometry": {"x": 80, "y": 180, "width": 520, "height": 360}},
            {"id": "caption", "type": "text", "geometry": {"x": 80, "y": 558, "width": 520, "height": 42}},
        ],
        "relations": [],
    }


def struct_def():
    return {"id": "image-caption", "members": ["photo", "caption"], "anchor": "photo"}


def test_individual_member_move_is_rejected_when_struct_relation_would_break():
    model = fixture()
    captured = capture_struct(model, struct_def())
    revised, trace = guarded_member_geometry_edit(model, captured, "caption", {"y": 600})
    assert trace["status"] == "rejected"
    assert trace["reason"] == "struct-invariant-violation"
    assert revised == model


def test_noop_geometry_edit_is_allowed_when_struct_invariants_survive():
    model = fixture()
    captured = capture_struct(model, struct_def())
    revised, trace = guarded_member_geometry_edit(model, captured, "caption", {"y": 558})
    assert trace["status"] == "applied"
    assert trace["validation"]["satisfied"] is True
    assert revised["objects"][1]["geometry"]["y"] == 558
