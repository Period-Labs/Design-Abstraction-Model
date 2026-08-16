from copy import deepcopy

from dam_experiment.motion_structs import (
    capture_motion_struct,
    guarded_motion_member_edit,
    move_motion_struct,
    validate_motion_struct_preservation,
)


def fixture():
    return {
        "timeline": [
            {
                "id": "visual",
                "type": "video",
                "semantic_role": "primary-visual",
                "start": 3.0,
                "duration": 5.0,
                "track": "v1",
                "spatial": {"x": 0, "y": 0, "width": 1920, "height": 1080},
                "style": {"opacity": 1.0},
            },
            {
                "id": "subtitle",
                "type": "text",
                "semantic_role": "subtitle",
                "content": "Craft beer weekend",
                "start": 3.4,
                "duration": 3.2,
                "track": "v2",
                "spatial": {"x": 180, "y": 820, "width": 1560, "height": 120},
                "style": {"align": "center", "weight": 700},
            },
            {
                "id": "label",
                "type": "text",
                "semantic_role": "context-label",
                "content": "TOKYO 2026",
                "start": 3.15,
                "duration": 2.0,
                "track": "v3",
                "spatial": {"x": 150, "y": 120, "width": 520, "height": 70},
                "style": {"align": "left", "weight": 500},
            },
            {
                "id": "music",
                "type": "audio",
                "semantic_role": "background-music",
                "start": 0.0,
                "duration": 20.0,
                "track": "a1",
            },
        ]
    }


def motion_struct():
    return {
        "id": "visual-subtitle-label",
        "kind": "motion-struct",
        "members": ["visual", "subtitle", "label"],
        "anchor": "visual",
        "preserved_relations": [
            "temporal-offset",
            "duration",
            "member-order",
            "spatial-treatment",
        ],
    }


def test_motion_struct_moves_in_time_and_preserves_internal_offsets():
    model = fixture()
    captured = capture_motion_struct(model, motion_struct())
    revised, trace = move_motion_struct(model, captured, anchor_start=10.0)
    assert trace["status"] == "applied"
    assert validate_motion_struct_preservation(model, revised, captured)["satisfied"] is True
    by_id = {i["id"]: i for i in revised["timeline"]}
    assert by_id["visual"]["start"] == 10.0
    assert by_id["subtitle"]["start"] == 10.4
    assert by_id["label"]["start"] == 10.15
    assert by_id["subtitle"]["duration"] == 3.2
    assert by_id["music"]["start"] == 0.0


def test_motion_struct_preserves_spatial_style_role_and_unrelated_tracks():
    model = fixture()
    original = deepcopy(model)
    captured = capture_motion_struct(model, motion_struct())
    revised, _ = move_motion_struct(model, captured, anchor_start=8.0)
    before = {i["id"]: i for i in original["timeline"]}
    after = {i["id"]: i for i in revised["timeline"]}
    for mid in ("visual", "subtitle", "label"):
        assert after[mid]["spatial"] == before[mid]["spatial"]
        assert after[mid]["style"] == before[mid]["style"]
        assert after[mid]["semantic_role"] == before[mid]["semantic_role"]
        assert after[mid]["track"] == before[mid]["track"]
    assert after["music"] == before["music"]


def test_motion_struct_validator_detects_temporal_relation_breakage():
    model = fixture()
    captured = capture_motion_struct(model, motion_struct())
    revised, _ = move_motion_struct(model, captured, anchor_start=10.0)
    by_id = {i["id"]: i for i in revised["timeline"]}
    by_id["subtitle"]["start"] += 0.5
    report = validate_motion_struct_preservation(model, revised, captured)
    assert report["satisfied"] is False
    assert any(f["type"] == "temporal-offset" for f in report["failures"])


def test_individual_timing_edit_is_rejected_when_it_breaks_struct():
    model = fixture()
    captured = capture_motion_struct(model, motion_struct())
    revised, trace = guarded_motion_member_edit(model, captured, "subtitle", {"start": 4.2})
    assert trace["status"] == "rejected"
    assert revised == model
