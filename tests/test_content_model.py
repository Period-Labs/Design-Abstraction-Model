from dam_experiment.brief import interpret_brief
from dam_experiment.content import apply_content_model, build_content_model


def fixture():
    return {
        "objects": [
            {"id": "headline", "semantic_role": "headline", "type": "text", "content": "OLD"},
            {"id": "date", "semantic_role": "event-date", "type": "text", "content": "OLD DATE"},
            {"id": "venue", "semantic_role": "venue", "type": "text", "content": "OLD VENUE"},
            {"id": "body", "semantic_role": "description", "type": "text", "content": "OLD BODY"},
            {"id": "hero", "semantic_role": "primary-visual", "type": "image", "asset": "old.jpg"},
        ]
    }


def test_extracts_provided_content_and_audience():
    text = "若い層向けのポスター。タイトル：夏のビール祭り\n日時：8月29日 11:00\n場所：中央公園\n写真：beer.jpg"
    model = build_content_model(text)
    values = {i["id"]: i for i in model["items"]}
    assert model["audience"] == ["young-adults"]
    assert values["headline"]["value"] == "夏のビール祭り"
    assert values["event-date"]["status"] == "provided"
    assert model["assets"][0]["value"] == "beer.jpg"


def test_missing_content_is_not_invented():
    model = build_content_model("写真を主役にしたクラフトビールのポスター")
    values = {i["id"]: i for i in model["items"]}
    assert values["headline"]["value"] is None
    assert values["headline"]["status"] == "required-but-missing"
    assert model["assets"][0]["status"] == "required-but-missing"


def test_applies_only_provided_content_with_provenance():
    cm = build_content_model("タイトル：夏のビール祭り\n日時：8月29日\n場所：中央公園\n写真：beer.jpg")
    model, trace = apply_content_model(fixture(), cm)
    objects = {o["id"]: o for o in model["objects"]}
    assert objects["headline"]["content"] == "夏のビール祭り"
    assert objects["hero"]["asset"] == "beer.jpg"
    assert objects["headline"]["content_provenance"]["source"] == "user"
    assert "description" in trace["missing_required"]


def test_brief_contains_content_model_and_audience():
    brief = interpret_brief("若い層向け。ポスター。タイトル：夏のビール祭り")
    assert "young-adults" in brief["audience"]
    assert brief["content_model"]["items"][0]["value"] == "夏のビール祭り"
