from dam_experiment.brief import interpret_brief


def test_visual_poster_direction_maps_to_structured_brief():
    result = interpret_brief("若い人向けのクラフトビールイベント。写真を印象的に使って、ポスターらしく力強い感じ。日時と場所は必ず読めるようにする。")
    assert result["medium"] == "print-poster"
    assert "increase-primary-visual-focus" in result["intent"]
    assert "increase-first-impression-impact" in result["intent"]
    assert "poster-like" in result["art_direction_cues"]
    assert "bold" in result["art_direction_cues"]
    assert any(c["type"] == "must-remain-legible" for c in result["constraints"])
    assert any(c["type"] == "preserve-date" for c in result["constraints"])
    assert any(c["type"] == "preserve-venue" for c in result["constraints"])
    assert result["interpretation"]["confidence"] > 0.5


def test_information_first_direction_maps_to_editorial_cues():
    result = interpret_brief("情報量が多いチラシ。落ち着いて読みやすく、内容を分かりやすく伝えたい。")
    assert result["medium"] == "single-page-graphic"
    assert "improve-information-understanding" in result["intent"]
    assert "support-reading-flow" in result["intent"]
    assert "calm" in result["art_direction_cues"]
    assert "readable" in result["art_direction_cues"]
    assert "moderate-to-high-information-density" in result["content_conditions"]


def test_unknown_meaning_is_not_fabricated():
    result = interpret_brief("なんとなく昨日見た映画みたいな感じ")
    assert result["art_direction_cues"] == []
    assert result["interpretation"]["unresolved"]
