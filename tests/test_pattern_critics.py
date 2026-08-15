from dam_experiment.critics import critique_pattern
from dam_experiment.projection import project_pattern


def fixture():
    return {
        "canvas":{"width":794,"height":1123},
        "objects":[
            {"id":"headline","type":"text","semantic_role":"headline","content":"夏のビール祭り","geometry":{"x":72,"y":78,"width":650,"height":120},"typography":{"font_family":"sans-serif","font_size":64,"line_height":1.1,"weight":700}},
            {"id":"date","type":"text","semantic_role":"event-date","content":"8.29 SAT — 8.30 SUN","geometry":{"x":76,"y":215,"width":380,"height":50},"typography":{"font_family":"sans-serif","font_size":28,"line_height":1.2,"weight":700}},
            {"id":"hero","type":"image","semantic_role":"primary-visual","asset":"beer.jpg","geometry":{"x":72,"y":300,"width":650,"height":470}},
            {"id":"body","type":"text","semantic_role":"description","content":"地域のブルワリーが集まる2日間。限定ビールとフードを楽しめます。","geometry":{"x":84,"y":810,"width":620,"height":110},"typography":{"font_family":"sans-serif","font_size":25,"line_height":1.55,"weight":400}},
            {"id":"venue","type":"text","semantic_role":"venue","content":"中央公園 芝生広場 / 11:00–20:00","geometry":{"x":84,"y":955,"width":620,"height":60},"typography":{"font_family":"sans-serif","font_size":24,"line_height":1.35,"weight":600}}
        ]
    }


def pattern(pid, axes):
    return {"id":pid,"evaluation_axes":axes}


def test_overlay_critic_marks_legibility_unknown_without_pixels():
    model, _ = project_pattern(fixture(), "poster-visual-overlay")
    result = critique_pattern(pattern("poster-visual-overlay", []), model)
    assert result["axes"]["overlay-legibility"] is None
    assert result["risks"][0]["status"] == "unknown"


def test_editorial_critic_detects_date_fragmentation():
    model, _ = project_pattern(fixture(), "editorial")
    result = critique_pattern(pattern("editorial", []), model)
    assert result["axes"]["date-fragmentation"] < 1.0
    assert any(r["risk"] == "event-date-wrap" for r in result["risks"])


def test_hero_critic_detects_separation_and_low_integration():
    model, _ = project_pattern(fixture(), "hero-dominant")
    result = critique_pattern(pattern("hero-dominant", []), model)
    assert result["axes"]["information-separation"] == 1.0
    assert result["axes"]["message-visual-integration"] == 0.0
