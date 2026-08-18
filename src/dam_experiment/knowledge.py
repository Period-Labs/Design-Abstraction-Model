from __future__ import annotations
import json
from pathlib import Path
from typing import Any


def load_patterns(directory: str | Path) -> list[dict[str, Any]]:
    root = Path(directory)
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(root.glob("*.json"))]


def _set_score(requested: list[str], available: list[str]) -> float:
    req = set(requested)
    if not req:
        return 0.5
    return len(req & set(available)) / len(req)


def _content_score(brief: dict[str, Any], pattern: dict[str, Any]) -> float:
    conditions = set(pattern.get("content_conditions", {}).get("preferred", []))
    observed = set(brief.get("content_conditions", []))
    if not conditions:
        return 0.5
    if not observed:
        return 0.5
    return len(conditions & observed) / len(conditions)


def score_pattern(brief: dict[str, Any], pattern: dict[str, Any]) -> dict[str, Any]:
    intent = _set_score(brief.get("intent", []), pattern.get("intent", []))
    medium = 1.0 if brief.get("medium") in pattern.get("medium_scope", []) else 0.0
    art = _set_score(brief.get("art_direction_cues", []), pattern.get("art_direction_cues", []))
    content = _content_score(brief, pattern)

    evidence = pattern.get("evidence", [])
    evidence_support = min(1.0, len(evidence) / 3.0)

    score = (
        0.32 * intent
        + 0.20 * medium
        + 0.20 * art
        + 0.18 * content
        + 0.10 * evidence_support
    )

    return {
        "pattern_id": pattern["id"],
        "name": pattern.get("name", pattern["id"]),
        "match": {
            "intent": round(intent, 3),
            "medium": round(medium, 3),
            "art_direction": round(art, 3),
            "content_conditions": round(content, 3),
            "evidence_support": round(evidence_support, 3),
        },
        "retrieval_score": round(score, 4),
        "explanation": "Retrieval score ranks contextual fit only; it is not a design quality score.",
    }


def retrieve_patterns(brief: dict[str, Any], patterns: list[dict[str, Any]], top_k: int = 3) -> list[dict[str, Any]]:
    ranked = [score_pattern(brief, p) for p in patterns]
    ranked.sort(key=lambda x: x["retrieval_score"], reverse=True)
    return ranked[:top_k]
