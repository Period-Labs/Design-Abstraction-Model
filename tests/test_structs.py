from copy import deepcopy

from dam_experiment.structs import capture_struct, move_struct, validate_struct_preservation


def fixture():
    return {
        "canvas": {"width": 794, "height": 1123},
        "objects": [
            {"id": "photo", "type": "image", "semantic_role": "primary-visual", "asset": "photo.jpg", "geometry": {"x": 80, "y": 180, "width": 520, "height": 360}},
            {"id": "caption", "type": "text", "semantic_role": "caption", "content": "Photo caption", "geometry": {"x": 80, "y": 558, "width": 520, "height": 42}, "typography": {"font_size": 18, "weight": 400}},
            {"id": "footer", "type": "text", "semantic_role": "footer", "content": "Footer", "geometry": {"x": 80, "y": 980, "width": 500, "height": 30}, "typography": {"font_size": 16, "weight": 400}},
        ],
    }


def image_caption_struct():
    return {
        "id": "image-caption",
        "kind": "struct",
        "members": ["photo", "caption"],
        "anchor": "photo",
        "preserved_relations": ["relative-position", "member-size", "caption-follows-image"],
    }


def logo_fixture():
    return {
        "canvas": {"width": 794, "height": 1123},
        "objects": [
            {"id": "mark", "type": "vector", "semantic_role": "brand-mark", "asset": "mark.svg", "geometry": {"x": 90, "y": 120, "width": 72, "height": 72}},
            {"id": "wordmark", "type": "text", "semantic_role": "wordmark", "content": "PERIOD", "geometry": {"x": 182, "y": 134, "width": 230, "height": 44}, "typography": {"font_size": 34, "weight": 700}},
            {"id": "tagline", "type": "text", "semantic_role": "tagline", "content": "Design systems for creative work", "geometry": {"x": 90, "y": 230, "width": 420, "height": 32}, "typography": {"font_size": 16, "weight": 400}},
        ],
    }


def logo_lockup_struct():
    return {
        "id": "logo-lockup",
        "kind": "struct",
        "members": ["mark", "wordmark"],
        "anchor": "mark",
        "preserved_relations": ["relative-position", "member-size", "brand-lockup"],
    }


def test_image_caption_struct_preserves_internal_geometry_when_moved():
    model = fixture()
    captured = capture_struct(model, image_caption_struct())
    revised, trace = move_struct(model, captured, anchor_x=180, anchor_y=300)
    assert trace["status"] == "applied"
    assert validate_struct_preservation(model, revised, captured)["satisfied"] is True
    assert revised["objects"][0]["geometry"]["x"] == 180
    assert revised["objects"][1]["geometry"]["x"] == 180
    assert revised["objects"][1]["geometry"]["y"] - revised["objects"][0]["geometry"]["y"] == 378


def test_image_caption_struct_preserves_content_asset_and_unrelated_objects():
    model = fixture()
    original = deepcopy(model)
    captured = capture_struct(model, image_caption_struct())
    revised, _ = move_struct(model, captured, anchor_x=150, anchor_y=260)
    by_id = {o["id"]: o for o in revised["objects"]}
    assert by_id["photo"]["asset"] == "photo.jpg"
    assert by_id["caption"]["content"] == "Photo caption"
    assert by_id["caption"]["typography"] == original["objects"][1]["typography"]
    assert by_id["footer"] == original["objects"][2]


def test_struct_validator_detects_broken_caption_relation():
    model = fixture()
    captured = capture_struct(model, image_caption_struct())
    revised, _ = move_struct(model, captured, anchor_x=150, anchor_y=260)
    by_id = {o["id"]: o for o in revised["objects"]}
    by_id["caption"]["geometry"]["y"] += 20
    report = validate_struct_preservation(model, revised, captured)
    assert report["satisfied"] is False
    assert any(f["type"] == "relative-position" for f in report["failures"])


def test_logo_lockup_struct_preserves_brand_relationships():
    model = logo_fixture()
    original = deepcopy(model)
    captured = capture_struct(model, logo_lockup_struct())
    revised, trace = move_struct(model, captured, anchor_x=390, anchor_y=300)
    assert trace["status"] == "applied"
    assert validate_struct_preservation(model, revised, captured)["satisfied"] is True
    by_id = {o["id"]: o for o in revised["objects"]}
    assert by_id["wordmark"]["geometry"]["x"] - by_id["mark"]["geometry"]["x"] == 92
    assert by_id["wordmark"]["geometry"]["y"] - by_id["mark"]["geometry"]["y"] == 14
    assert by_id["mark"]["asset"] == "mark.svg"
    assert by_id["wordmark"]["content"] == "PERIOD"
    assert by_id["tagline"] == original["objects"][2]
