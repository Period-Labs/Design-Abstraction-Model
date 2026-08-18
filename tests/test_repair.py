from dam_experiment.critics import critique_pattern
from dam_experiment.projection import project_pattern
from dam_experiment.repair import critic_guided_repair


def fixture():
    return {
        "canvas":{"width":794,"height":1123},
        "objects":[
            {"id":"headline","type":"text","content":"夏のビール祭り","geometry":{"x":72,"y":78,"width":650,"height":120},"typography":{"font_family":"sans-serif","font_size":64,"line_height":1.1,"weight":700}},
            {"id":"date","type":"text","content":"8.29 SAT — 8.30 SUN","geometry":{"x":76,"y":215,"width":380,"height":50},"typography":{"font_family":"sans-serif","font_size":28,"line_height":1.2,"weight":700}},
            {"id":"hero","type":"image","semantic_role":"primary-visual","asset":"beer.jpg","geometry":{"x":72,"y":300,"width":650,"height":470}},
            {"id":"body","type":"text","content":"説明","geometry":{"x":84,"y":810,"width":620,"height":110},"typography":{"font_family":"sans-serif","font_size":25,"line_height":1.55,"weight":400}},
            {"id":"venue","type":"text","content":"会場","geometry":{"x":84,"y":955,"width":620,"height":60},"typography":{"font_family":"sans-serif","font_size":24,"line_height":1.35,"weight":600}}
        ]
    }


def test_editorial_date_wrap_is_repaired_without_copy_change():
    projected, _ = project_pattern(fixture(), "editorial")
    pattern = {"id":"editorial","evaluation_axes":[]}
    before_content = next(o for o in projected["objects"] if o["id"] == "date")["content"]
    result = critic_guided_repair(pattern, projected)
    after = next(o for o in result["model"]["objects"] if o["id"] == "date")
    assert result["repairs"][0]["status"] == "repaired"
    assert after["content"] == before_content
    assert result["after_critique"]["axes"]["date-fragmentation"] == 1.0


def test_overlay_unknown_legibility_is_not_fake_repaired():
    projected, _ = project_pattern(fixture(), "poster-visual-overlay")
    pattern = {"id":"poster-visual-overlay","evaluation_axes":[]}
    result = critic_guided_repair(pattern, projected)
    assert result["repairs"] == []
    assert any(r["risk"] == "overlay-legibility-unknown" for r in result["unresolved_unknowns"])
