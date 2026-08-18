from dam_experiment.knowledge import retrieve_patterns


def test_visual_first_prefers_overlay():
    brief = {
        "medium": "print-poster",
        "intent": ["increase-primary-visual-focus", "increase-first-impression-impact"],
        "art_direction_cues": ["poster-like", "bold", "visual-first"],
        "content_conditions": ["one-strong-primary-visual", "relatively-low-information-density"],
    }
    patterns = [
        {"id": "poster-visual-overlay", "name": "Overlay", "intent": brief["intent"], "medium_scope": ["print-poster"], "art_direction_cues": brief["art_direction_cues"], "content_conditions": {"preferred": ["one-strong-primary-visual", "relatively-low-information-density", "headline-can-overlay-visual"]}, "evidence": [{}]},
        {"id": "editorial", "name": "Editorial", "intent": ["improve-information-understanding"], "medium_scope": ["print-poster"], "art_direction_cues": ["editorial"], "content_conditions": {"preferred": ["moderate-to-high-information-density"]}, "evidence": []},
    ]
    result = retrieve_patterns(brief, patterns)
    assert result[0]["pattern_id"] == "poster-visual-overlay"


def test_information_first_prefers_editorial():
    brief = {
        "medium": "print-poster",
        "intent": ["improve-information-understanding", "support-reading-flow"],
        "art_direction_cues": ["editorial", "calm", "readable"],
        "content_conditions": ["moderate-to-high-information-density", "multiple-semantic-groups", "reading-order-is-important"],
    }
    patterns = [
        {"id": "poster-visual-overlay", "name": "Overlay", "intent": ["increase-primary-visual-focus"], "medium_scope": ["print-poster"], "art_direction_cues": ["bold"], "content_conditions": {"preferred": ["one-strong-primary-visual"]}, "evidence": [{}]},
        {"id": "editorial", "name": "Editorial", "intent": brief["intent"], "medium_scope": ["print-poster"], "art_direction_cues": brief["art_direction_cues"], "content_conditions": {"preferred": brief["content_conditions"]}, "evidence": []},
    ]
    result = retrieve_patterns(brief, patterns)
    assert result[0]["pattern_id"] == "editorial"
