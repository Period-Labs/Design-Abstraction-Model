from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .content import build_content_model


@dataclass(frozen=True)
class Rule:
    value: str
    terms: tuple[str, ...]


INTENT_RULES = (
    Rule("increase-primary-visual-focus", ("写真を印象的", "写真を主役", "ビジュアルを主役", "visual-first", "visual first", "image-led")),
    Rule("increase-first-impression-impact", ("インパクト", "力強", "bold", "impact", "目を引")),
    Rule("integrate-message-and-primary-visual", ("一体感", "写真と文字", "写真とタイトル", "integrate", "immersive")),
    Rule("improve-information-understanding", ("わかりやす", "分かりやす", "理解", "情報を伝", "informative")),
    Rule("support-reading-flow", ("読みやす", "読ませ", "reading", "readable")),
)

ART_RULES = (
    Rule("poster-like", ("ポスターらし", "poster-like", "poster like")),
    Rule("bold", ("力強", "大胆", "bold")),
    Rule("visual-first", ("写真を印象的", "写真を主役", "visual-first", "visual first")),
    Rule("urban", ("都会的", "urban", "city-like")),
    Rule("friendly", ("親しみ", "friendly", "approachable")),
    Rule("calm", ("落ち着", "calm")),
    Rule("readable", ("読みやす", "readable")),
    Rule("structured", ("整理", "構造的", "structured")),
    Rule("editorial", ("エディトリアル", "editorial")),
)

CONTENT_RULES = (
    Rule("one-strong-primary-visual", ("写真を印象的", "写真を主役", "メイン写真", "hero image")),
    Rule("headline-can-overlay-visual", ("写真に文字", "写真上", "オーバーレイ", "overlay")),
    Rule("moderate-to-high-information-density", ("情報量が多", "情報が多", "詳細情報", "many details")),
    Rule("multiple-semantic-groups", ("複数の情報", "いくつかの情報", "multiple information")),
    Rule("reading-order-is-important", ("順番に読", "読み順", "reading order")),
)

CONSTRAINT_RULES = (
    ("must-remain-legible", ("必ず読め", "読めるよう", "可読性", "legible")),
    ("preserve-date", ("日時", "日付", "date")),
    ("preserve-venue", ("場所", "会場", "venue")),
)


def _matches(text: str, rules: tuple[Rule, ...]) -> tuple[list[str], list[dict[str, Any]]]:
    values: list[str] = []
    evidence: list[dict[str, Any]] = []
    lower = text.lower()
    for rule in rules:
        hits = [term for term in rule.terms if term.lower() in lower]
        if hits:
            values.append(rule.value)
            evidence.append({"value": rule.value, "matched_terms": hits})
    return values, evidence


def _infer_medium(text: str) -> tuple[str, dict[str, Any]]:
    lower = text.lower()
    if any(t in lower for t in ("ポスター", "poster")):
        return "print-poster", {"value": "print-poster", "matched_terms": ["poster/ポスター"]}
    if any(t in lower for t in ("チラシ", "フライヤー", "flyer")):
        return "single-page-graphic", {"value": "single-page-graphic", "matched_terms": ["flyer/チラシ"]}
    return "single-page-graphic", {"value": "single-page-graphic", "matched_terms": [], "inferred_default": True}


def interpret_brief(text: str) -> dict[str, Any]:
    """Interpret free-form direction into the current Creative Brief contract."""
    intent, intent_evidence = _matches(text, INTENT_RULES)
    art, art_evidence = _matches(text, ART_RULES)
    content, content_evidence = _matches(text, CONTENT_RULES)
    medium, medium_evidence = _infer_medium(text)
    content_model = build_content_model(text)

    lower = text.lower()
    constraints = []
    constraint_evidence = []
    for value, terms in CONSTRAINT_RULES:
        hits = [term for term in terms if term.lower() in lower]
        if hits:
            constraints.append({"type": value, "hard": True})
            constraint_evidence.append({"value": value, "matched_terms": hits})

    if not intent:
        intent = ["improve-information-understanding"]
        intent_evidence.append({"value": intent[0], "matched_terms": [], "inferred_default": True})

    recognized_terms = []
    for group in (intent_evidence, art_evidence, content_evidence, constraint_evidence):
        for item in group:
            recognized_terms.extend(item.get("matched_terms", []))

    confidence_parts = [
        1.0 if medium_evidence.get("matched_terms") else 0.5,
        min(1.0, len(intent_evidence) / 2),
        min(1.0, len(art_evidence) / 3) if art_evidence else 0.25,
        min(1.0, len(content_evidence) / 2) if content_evidence else 0.25,
        1.0 if content_model.get("audience") else 0.5,
    ]

    missing = [i["semantic_role"] for i in content_model["items"] if i["status"] == "required-but-missing"]
    missing += [a["semantic_role"] for a in content_model["assets"] if a["status"] == "required-but-missing"]

    return {
        "brief_version": "0.2-experimental",
        "source_text": text,
        "medium": medium,
        "intent": list(dict.fromkeys(intent)),
        "audience": content_model.get("audience", []),
        "art_direction_cues": list(dict.fromkeys(art)),
        "content_conditions": list(dict.fromkeys(content)),
        "constraints": constraints,
        "content_model": content_model,
        "interpretation": {
            "evidence": {
                "medium": medium_evidence,
                "intent": intent_evidence,
                "art_direction": art_evidence,
                "content_conditions": content_evidence,
                "constraints": constraint_evidence,
                "audience": content_model.get("interpretation", {}).get("audience_evidence", []),
            },
            "confidence": round(sum(confidence_parts) / len(confidence_parts), 3),
            "recognized_terms": list(dict.fromkeys(recognized_terms)),
            "unresolved": [
                *[f"Required content is missing: {role}" for role in missing],
                "Taste terms without an explicit rule remain in source_text only.",
                "Missing copy/assets are not invented by the deterministic interpreter.",
            ],
            "policy": "explicit evidence first; provided/proposed/missing content remain distinct; interpreter is replaceable",
        },
    }
