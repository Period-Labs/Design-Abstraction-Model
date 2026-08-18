from copy import deepcopy

from dam_experiment.struct_adapters import HtmlStructAdapter, MotionStructAdapter, PaperStructAdapter
from dam_experiment.struct_core import capture_struct_core, transform_struct_core, validate_struct_core


def test_struct_core_uses_paper_relation_adapter():
    model = {
        "objects": [
            {"id": "image", "geometry": {"x": 10, "y": 20, "width": 100, "height": 80}},
            {"id": "caption", "geometry": {"x": 10, "y": 110, "width": 100, "height": 20}},
        ],
        "relations": [],
        "structs": [{"id": "image-caption", "kind": "struct", "members": ["image", "caption"], "anchor": "image"}],
    }
    original = deepcopy(model)
    adapter = PaperStructAdapter()
    captured = capture_struct_core(model, "image-caption", adapter)
    revised, trace = transform_struct_core(
        model,
        captured,
        adapter,
        {"operation": "move", "anchor_x": 40, "anchor_y": 60},
    )
    assert trace["status"] == "applied"
    assert revised["objects"][0]["geometry"]["x"] == 40
    assert revised["objects"][1]["geometry"]["y"] == 150
    assert validate_struct_core(model, revised, captured, adapter)["satisfied"]
    assert model == original


def test_struct_core_uses_html_relation_adapter_and_nested_leaf_resolution():
    model = {
        "nodes": [
            {"id": "source", "parent": None},
            {"id": "target", "parent": None},
            {"id": "image", "parent": "source", "asset": "hero.jpg", "style": {"display": "block"}},
            {"id": "logo", "parent": "source", "semantic_role": "brand-mark", "style": {"width": "24px"}},
            {"id": "wordmark", "parent": "source", "content": "ACME", "semantic_role": "brand-name", "style": {"font-weight": 700}},
            {"id": "title", "parent": "source", "content": "Card title", "semantic_role": "headline", "style": {"margin": 0}},
        ],
        "structs": [
            {"id": "brand", "kind": "struct", "members": ["logo", "wordmark"]},
            {"id": "card", "kind": "struct", "members": ["image", {"struct": "brand"}, "title"]},
        ],
    }
    adapter = HtmlStructAdapter()
    captured = capture_struct_core(model, "card", adapter)
    assert captured["leaf_members"] == ["image", "logo", "wordmark", "title"]
    revised, trace = transform_struct_core(
        model,
        captured,
        adapter,
        {"operation": "move", "target_parent": "target"},
    )
    assert trace["status"] == "applied"
    moved = [n for n in revised["nodes"] if n["id"] in captured["leaf_members"]]
    assert {n["parent"] for n in moved} == {"target"}
    assert validate_struct_core(model, revised, captured, adapter)["satisfied"]


def test_struct_core_uses_motion_relation_adapter():
    model = {
        "timeline": [
            {"id": "visual", "start": 3.0, "duration": 2.0, "track": "video", "spatial": {"x": 0, "y": 0}, "style": {}, "semantic_role": "primary-visual"},
            {"id": "subtitle", "start": 3.4, "duration": 1.2, "track": "overlay", "spatial": {"x": 20, "y": 80}, "style": {"size": 32}, "semantic_role": "subtitle"},
        ],
        "structs": [{"id": "scene-message", "kind": "struct", "members": ["visual", "subtitle"], "anchor": "visual"}],
    }
    adapter = MotionStructAdapter()
    captured = capture_struct_core(model, "scene-message", adapter)
    revised, trace = transform_struct_core(
        model,
        captured,
        adapter,
        {"operation": "move", "anchor_start": 10.0},
    )
    assert trace["status"] == "applied"
    starts = {item["id"]: item["start"] for item in revised["timeline"]}
    assert starts["visual"] == 10.0
    assert starts["subtitle"] == 10.4
    assert validate_struct_core(model, revised, captured, adapter)["satisfied"]


def test_struct_core_rejects_relation_adapter_medium_mismatch():
    model = {
        "objects": [{"id": "a", "geometry": {"x": 0, "y": 0, "width": 10, "height": 10}}],
        "relations": [],
        "structs": [{"id": "one", "kind": "struct", "members": ["a"], "anchor": "a"}],
    }
    captured = capture_struct_core(model, "one", PaperStructAdapter())
    revised, trace = transform_struct_core(
        model,
        captured,
        HtmlStructAdapter(),
        {"operation": "move", "target_parent": "target"},
    )
    assert revised == model
    assert trace["status"] == "rejected"
    assert trace["reason"] == "relation-adapter-medium-mismatch"
