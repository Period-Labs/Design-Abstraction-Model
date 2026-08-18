from copy import deepcopy

from dam_experiment.projection import project_pattern


def fixture():
    return {
        "canvas": {"width": 794, "height": 1123},
        "objects": [
            {"id":"headline","type":"text","content":"夏のビール祭り","geometry":{"x":72,"y":78,"width":650,"height":120},"typography":{"font_size":64,"weight":700}},
            {"id":"date","type":"text","content":"8.29 SAT — 8.30 SUN","geometry":{"x":76,"y":215,"width":380,"height":50},"typography":{"font_size":28,"weight":700}},
            {"id":"hero","type":"image","asset":"beer.jpg","geometry":{"x":72,"y":300,"width":650,"height":470}},
            {"id":"body","type":"text","content":"説明","geometry":{"x":84,"y":810,"width":620,"height":110},"typography":{"font_size":25,"weight":400}},
            {"id":"venue","type":"text","content":"会場","geometry":{"x":84,"y":955,"width":620,"height":60},"typography":{"font_size":24,"weight":600}}
        ]
    }


def objects(model):
    return {o["id"]: o for o in model["objects"]}


def test_overlay_projection_preserves_content_and_asset():
    model = fixture(); original = deepcopy(model)
    projected, trace = project_pattern(model, "poster-visual-overlay")
    before, after = objects(original), objects(projected)
    assert after["headline"]["content"] == before["headline"]["content"]
    assert after["hero"]["asset"] == before["hero"]["asset"]
    assert after["hero"]["geometry"]["width"] == 794
    assert after["headline"]["render_style"]["overlay"] is True
    assert trace["status"] == "applied"
    assert model == original


def test_editorial_projection_changes_composition_strategy():
    projected, _ = project_pattern(fixture(), "editorial")
    obj = objects(projected)
    assert obj["headline"]["geometry"]["x"] < obj["hero"]["geometry"]["x"]
    assert obj["body"]["geometry"]["width"] < obj["hero"]["geometry"]["width"]


def test_unknown_pattern_is_non_destructive():
    model = fixture(); original = deepcopy(model)
    projected, trace = project_pattern(model, "unknown")
    assert projected == original
    assert trace["status"] == "unsupported"
