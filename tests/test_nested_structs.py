from copy import deepcopy

from dam_experiment.nested_structs import (
    capture_nested_struct,
    move_child_struct_with_parent_guard,
    move_nested_struct,
    resolve_struct_leaves,
    validate_nested_preservation,
)


def fixture():
    return {
        "canvas": {"width": 794, "height": 1123},
        "objects": [
            {"id": "image", "type": "image", "semantic_role": "card-image", "asset": "photo.jpg", "geometry": {"x": 80, "y": 160, "width": 520, "height": 300}},
            {"id": "logo-mark", "type": "image", "semantic_role": "logo-mark", "asset": "mark.svg", "geometry": {"x": 80, "y": 490, "width": 42, "height": 42}},
            {"id": "wordmark", "type": "text", "semantic_role": "wordmark", "content": "Period", "geometry": {"x": 136, "y": 492, "width": 170, "height": 38}, "typography": {"font_size": 28, "weight": 700}},
            {"id": "title", "type": "text", "semantic_role": "title", "content": "Card title", "geometry": {"x": 80, "y": 560, "width": 520, "height": 58}, "typography": {"font_size": 34, "weight": 700}},
            {"id": "meta", "type": "text", "semantic_role": "meta", "content": "2026.08.17", "geometry": {"x": 80, "y": 636, "width": 220, "height": 32}, "typography": {"font_size": 18, "weight": 400}},
            {"id": "footer", "type": "text", "semantic_role": "footer", "content": "Footer", "geometry": {"x": 80, "y": 980, "width": 500, "height": 30}, "typography": {"font_size": 16, "weight": 400}},
        ],
        "relations": [],
    }


def structs():
    return [
        {
            "id": "brand-lockup",
            "kind": "struct",
            "members": ["logo-mark", "wordmark"],
            "anchor": "logo-mark",
            "preserved_relations": ["relative-position", "member-size"],
        },
        {
            "id": "card",
            "kind": "struct",
            "members": ["image", {"struct": "brand-lockup"}, "title", "meta"],
            "anchor": "image",
            "preserved_relations": ["relative-position", "member-size"],
        },
    ]


def test_nested_struct_resolves_child_to_leaf_objects():
    assert resolve_struct_leaves("card", structs()) == ["image", "logo-mark", "wordmark", "title", "meta"]


def test_parent_move_preserves_parent_and_child_structs():
    model = fixture()
    original = deepcopy(model)
    revised, trace = move_nested_struct(model, "card", structs(), anchor_x=160, anchor_y=260)
    assert trace["status"] == "applied"
    assert trace["leaf_members"] == ["image", "logo-mark", "wordmark", "title", "meta"]
    report = validate_nested_preservation(model, revised, "card", structs())
    assert report["satisfied"] is True
    by_id = {o["id"]: o for o in revised["objects"]}
    assert by_id["wordmark"]["geometry"]["x"] - by_id["logo-mark"]["geometry"]["x"] == 56
    assert by_id["footer"] == original["objects"][-1]


def test_child_move_is_rejected_when_it_breaks_parent_composition():
    model = fixture()
    revised, trace = move_child_struct_with_parent_guard(
        model,
        "card",
        "brand-lockup",
        structs(),
        anchor_x=320,
        anchor_y=490,
    )
    assert trace["status"] == "rejected"
    assert trace["reason"] == "parent-struct-invariant-violation"
    assert revised == model


def test_nested_struct_cycle_is_rejected():
    cyclic = [
        {"id": "a", "members": [{"struct": "b"}], "anchor": {"struct": "b"}},
        {"id": "b", "members": [{"struct": "a"}], "anchor": {"struct": "a"}},
    ]
    try:
        resolve_struct_leaves("a", cyclic)
        assert False, "expected cycle rejection"
    except ValueError as exc:
        assert "cycle" in str(exc)
