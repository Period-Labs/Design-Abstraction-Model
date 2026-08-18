from pathlib import Path

from dam_experiment.generate import generate_from_brief


def _fixture():
    return {
        "canvas": {"width": 794, "height": 1123},
        "objects": [
            {"id":"headline","type":"text","semantic_role":"headline","content":"夏のビール祭り","geometry":{"x":72,"y":78,"width":650,"height":120},"typography":{"font_family":"sans-serif","font_size":64,"line_height":1.1,"weight":700},"visual_prominence":0.95},
            {"id":"date","type":"text","semantic_role":"event-date","content":"8.29 SAT — 8.30 SUN","geometry":{"x":76,"y":215,"width":380,"height":50},"typography":{"font_family":"sans-serif","font_size":28,"line_height":1.2,"weight":700},"visual_prominence":0.72},
            {"id":"hero","type":"image","semantic_role":"primary-visual","asset":"beer.jpg","geometry":{"x":72,"y":300,"width":650,"height":470},"visual_prominence":0.9},
            {"id":"body","type":"text","semantic_role":"description","content":"説明","geometry":{"x":84,"y":810,"width":620,"height":110},"typography":{"font_family":"sans-serif","font_size":25,"line_height":1.55,"weight":400},"visual_prominence":0.48},
            {"id":"venue","type":"text","semantic_role":"venue","content":"中央公園 / 11:00–20:00","geometry":{"x":84,"y":955,"width":620,"height":60},"typography":{"font_family":"sans-serif","font_size":24,"line_height":1.35,"weight":600},"visual_prominence":0.58}
        ],
        "relations": [],
        "constraints": []
    }


def _patterns():
    return [
        {"id":"poster-visual-overlay","name":"Poster / Visual Overlay","intent":["increase-primary-visual-focus","increase-first-impression-impact"],"medium_scope":["print-poster"],"art_direction_cues":["poster-like","bold","immersive"],"content_conditions":{"preferred":["one-strong-primary-visual","relatively-low-information-density"]},"evaluation_axes":["primary-visual-focus"],"evidence":[]},
        {"id":"editorial","name":"Editorial","intent":["improve-information-understanding"],"medium_scope":["print-poster"],"art_direction_cues":["editorial"],"content_conditions":{"preferred":["moderate-to-high-information-density"]},"evaluation_axes":["reading-flow"],"evidence":[]}
    ]


def test_generate_from_brief_returns_ranked_svg_candidates():
    brief = {
        "intent":["increase-primary-visual-focus","increase-first-impression-impact"],
        "medium":"print-poster",
        "art_direction_cues":["poster-like","bold","immersive"],
        "content_conditions":["one-strong-primary-visual","relatively-low-information-density"]
    }
    result = generate_from_brief(brief, _fixture(), _patterns(), top_k=2)
    assert result["candidates"][0]["pattern"]["pattern_id"] == "poster-visual-overlay"
    assert "<svg" in result["candidates"][0]["svg"]
    assert result["candidates"][0]["final_critique"]["pattern_id"] == "poster-visual-overlay"
