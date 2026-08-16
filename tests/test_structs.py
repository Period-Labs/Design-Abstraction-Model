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


def commerce_fixture():
    return {
        "canvas": {"width": 794, "height": 1123},
        "objects": [
            {"id": "price", "type": "text", "semantic_role": "price", "content": "¥3,980", "geometry": {"x": 90, "y": 700, "width": 210, "height": 70}, "typography": {"font_size": 48, "weight": 700}, "visual_prominence": 0.9},
            {"id": "cta", "type": "shape-text", "semantic_role": "call-to-action", "content": "購入する", "geometry": {"x": 90, "y": 792, "width": 280, "height": 72}, "visual_prominence": 0.82},
            {"id": "legal", "type": "text", "semantic_role": "legal", "content": "税込・送料別", "geometry": {"x": 90, "y": 900, "width": 280, "height": 30}, "typography": {"font_size": 15, "weight": 400}},
        ],
    }


def price_cta_struct():
    return {
        "id": "price-cta",
        "kind": "struct",
        "members": ["price", "cta"],
        "anchor": "price",
        "preserved_relations": ["relative-position", "member-size", "cta-follows-price", "action-hierarchy"],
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


def test_price_cta_struct_preserves_action_block_relationships():
    model = commerce_fixture()
    original = deepcopy(model)
    captured = capture_struct(model, price_cta_struct())
    revised, trace = move_struct(model, captured, anchor_x=390, anchor_y=620)
    assert trace["status"] == "applied"
    assert validate_struct_preservation(model, revised, captured)["satisfied"] is True
    by_id = {o["id"]: o for o in revised["objects"]}
    assert by_id["cta"]["geometry"]["y"] - by_id["price"]["geometry"]["y"] == 92
    assert by_id["price"]["content"] == "¥3,980"
    assert by_id["cta"]["content"] == "購入する"
    assert by_id["legal"] == original["objects"][2]
