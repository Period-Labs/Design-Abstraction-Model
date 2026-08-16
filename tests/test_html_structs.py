from dam_experiment.html_structs import capture_html_struct, move_html_struct, validate_html_struct_preservation


def fixture():
    return {
        "medium": "html-ui",
        "nodes": [
            {"id": "root", "type": "container", "parent": None},
            {"id": "column-a", "type": "container", "parent": "root"},
            {"id": "column-b", "type": "container", "parent": "root"},
            {"id": "card-image", "type": "image", "semantic_role": "primary-visual", "parent": "column-a", "asset": "beer.jpg", "style": {"aspect_ratio": "4/3", "border_radius": 12}},
            {"id": "card-title", "type": "text", "semantic_role": "headline", "parent": "column-a", "content": "Craft Beer Festival", "style": {"font_size": 28, "font_weight": 700, "margin_top": 16}},
            {"id": "card-meta", "type": "text", "semantic_role": "metadata", "parent": "column-a", "content": "Aug 29–30", "style": {"font_size": 16, "margin_top": 8}},
            {"id": "aside", "type": "text", "semantic_role": "aside", "parent": "column-b", "content": "Other content", "style": {"font_size": 14}},
        ],
    }


def card_struct():
    return {
        "id": "event-card",
        "kind": "struct",
        "members": ["card-image", "card-title", "card-meta"],
        "preserved_relations": ["member-order", "member-style", "content-role-binding"],
    }


def test_html_card_struct_can_move_between_containers_without_losing_internal_relations():
    model = fixture()
    captured = capture_html_struct(model, card_struct())
    revised, trace = move_html_struct(model, captured, target_parent="column-b")
    assert trace["status"] == "applied"
    assert validate_html_struct_preservation(model, revised, captured)["satisfied"] is True
    by_id = {n["id"]: n for n in revised["nodes"]}
    assert by_id["card-image"]["parent"] == "column-b"
    assert by_id["card-title"]["parent"] == "column-b"
    assert by_id["card-meta"]["parent"] == "column-b"
    assert by_id["aside"]["content"] == "Other content"


def test_html_struct_validator_detects_internal_order_breakage():
    model = fixture()
    captured = capture_html_struct(model, card_struct())
    revised, _ = move_html_struct(model, captured, target_parent="column-b")
    # reorder the nodes in document order while keeping them in the same container
    nodes = revised["nodes"]
    title_index = next(i for i, n in enumerate(nodes) if n["id"] == "card-title")
    meta_index = next(i for i, n in enumerate(nodes) if n["id"] == "card-meta")
    nodes[title_index], nodes[meta_index] = nodes[meta_index], nodes[title_index]
    report = validate_html_struct_preservation(model, revised, captured)
    assert report["satisfied"] is False
    assert any(f["type"] == "member-order" for f in report["failures"])


def test_html_struct_validator_detects_member_style_mutation():
    model = fixture()
    captured = capture_html_struct(model, card_struct())
    revised, _ = move_html_struct(model, captured, target_parent="column-b")
    by_id = {n["id"]: n for n in revised["nodes"]}
    by_id["card-title"]["style"]["font_size"] = 18
    report = validate_html_struct_preservation(model, revised, captured)
    assert report["satisfied"] is False
    assert any(f["type"] == "member-style" for f in report["failures"])
