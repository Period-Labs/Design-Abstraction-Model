from dam_experiment.content import build_content_model
from dam_experiment.content_specialist import propose_missing_content


def test_proposes_headline_from_source_phrase_but_not_facts():
    cm = build_content_model("若い層向けのクラフトビールイベントのポスター。写真を主役にする。")
    proposed, trace = propose_missing_content(cm, "若い層向けのクラフトビールイベントのポスター。写真を主役にする。")
    items = {i["semantic_role"]: i for i in proposed["items"]}
    assert items["headline"]["status"] == "proposed"
    assert "クラフトビールイベント" in items["headline"]["value"]
    assert items["event-date"]["status"] == "required-but-missing"
    assert items["venue"]["status"] == "required-but-missing"
    blocked = {b["role"] for b in trace["blocked"]}
    assert {"event-date", "venue"} <= blocked


def test_provided_headline_is_never_overwritten():
    source = "タイトル：真夏のクラフトビールフェス\n日時：8月29日\n場所：中央公園"
    cm = build_content_model(source)
    proposed, trace = propose_missing_content(cm, source)
    headline = next(i for i in proposed["items"] if i["semantic_role"] == "headline")
    assert headline["status"] == "provided"
    assert headline["value"] == "真夏のクラフトビールフェス"
    assert not any(p["role"] == "headline" for p in trace["proposals"])
