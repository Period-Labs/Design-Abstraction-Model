from pathlib import Path

from dam_experiment.create import create_from_text


ROOT = Path(__file__).resolve().parents[1]


def test_create_from_text_writes_brief_and_svg_candidates(tmp_path):
    result = create_from_text(
        "クラフトビールイベントのポスター。写真を印象的に使って、ポスターらしく力強い感じ。日時と場所は必ず読めるようにする。",
        ROOT / "examples/a4-event-flyer/base.json",
        ROOT / "knowledge/patterns",
        tmp_path,
        top_k=2,
    )
    assert (tmp_path / "brief.json").exists()
    assert (tmp_path / "result.json").exists()
    assert len(result["candidates"]) == 2
    assert result["candidates"][0]["pattern"]["pattern_id"] == "poster-visual-overlay"
    for candidate in result["candidates"]:
        assert (tmp_path / candidate["file"]).exists()
