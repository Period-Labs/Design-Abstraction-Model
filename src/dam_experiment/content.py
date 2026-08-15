from __future__ import annotations
import re
from copy import deepcopy
from typing import Any


FIELD_PATTERNS = {
    "headline": (r"(?:タイトル|見出し|headline)\s*[:：]\s*([^\n。]+)",),
    "event-date": (r"(?:日時|日付|開催日|date)\s*[:：]\s*([^\n。]+)",),
    "venue": (r"(?:場所|会場|venue)\s*[:：]\s*([^\n。]+)",),
    "description": (r"(?:説明|本文|紹介|description)\s*[:：]\s*([^\n]+)",),
    "primary-visual": (r"(?:写真|画像|メイン画像|image)\s*[:：]\s*([^\n。]+)",),
}

AUDIENCE_RULES = (
    ("young-adults", ("若い層", "若者", "20代", "30代", "young adults", "young people")),
    ("families", ("家族", "ファミリー", "親子", "family", "families")),
    ("business-professionals", ("ビジネス層", "経営者", "会社員", "business professionals")),
    ("local-community", ("地域の人", "地域住民", "地元", "local community")),
)


def _explicit_field(text: str, role: str) -> tuple[str | None, list[str]]:
    for pattern in FIELD_PATTERNS.get(role, ()):
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return match.group(1).strip(), [match.group(0)]
    return None, []


def _audience(text: str) -> tuple[list[str], list[dict[str, Any]]]:
    lower = text.lower()
    values, evidence = [], []
    for value, terms in AUDIENCE_RULES:
        hits = [t for t in terms if t.lower() in lower]
        if hits:
            values.append(value)
            evidence.append({"value": value, "matched_terms": hits})
    return values, evidence


def build_content_model(text: str) -> dict[str, Any]:
    items = []
    evidence = {}
    for role in ("headline", "event-date", "venue", "description"):
        value, hits = _explicit_field(text, role)
        evidence[role] = hits
        items.append({
            "id": role,
            "semantic_role": role,
            "kind": "text",
            "value": value,
            "status": "provided" if value else "required-but-missing",
            "provenance": {"source": "user", "evidence": hits} if value else {"source": "requirement"},
        })

    asset, asset_hits = _explicit_field(text, "primary-visual")
    wants_visual = any(term in text.lower() for term in ("写真", "画像", "ビジュアル", "visual", "image"))
    assets = [{
        "id": "primary-visual",
        "semantic_role": "primary-visual",
        "kind": "image",
        "value": asset,
        "status": "provided" if asset else ("required-but-missing" if wants_visual else "optional"),
        "provenance": {"source": "user", "evidence": asset_hits} if asset else {"source": "requirement" if wants_visual else "none"},
    }]

    audience, audience_evidence = _audience(text)
    return {
        "content_model_version": "0.1-experimental",
        "audience": audience,
        "items": items,
        "assets": assets,
        "interpretation": {
            "audience_evidence": audience_evidence,
            "field_evidence": evidence,
            "policy": "provided facts and proposed content are distinct; missing required values are explicit",
        },
    }


def _missing_placeholder(role: str) -> str:
    return f"[{role.upper()} REQUIRED]"


def apply_content_model(fixture: dict[str, Any], content_model: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    """Materialize content while preventing fixture sample text from leaking.

    Required-but-missing content replaces fixture sample values with explicit
    placeholders. This prevents reference content from masquerading as user data.
    """
    model = deepcopy(fixture)
    objects = {o["id"]: o for o in model.get("objects", [])}
    applied, missing = [], []

    for item in content_model.get("items", []):
        oid = item["id"]
        target = objects.get(oid)
        if item.get("status") == "provided" and target:
            target["content"] = item["value"]
            target["content_status"] = "provided"
            target["content_provenance"] = item["provenance"]
            applied.append({"object": oid, "property": "content", "status": "provided"})
        elif item.get("status") == "required-but-missing":
            missing.append(oid)
            if target:
                target["content"] = _missing_placeholder(item["semantic_role"])
                target["content_status"] = "required-but-missing"
                target["content_provenance"] = {"source": "placeholder", "for": item["semantic_role"]}
                applied.append({"object": oid, "property": "content", "status": "placeholder"})

    for asset in content_model.get("assets", []):
        oid = asset["id"]
        target = objects.get("hero") if oid == "primary-visual" else objects.get(oid)
        if asset.get("status") == "provided" and target:
            target["asset"] = asset["value"]
            target["asset_status"] = "provided"
            target["asset_provenance"] = asset["provenance"]
            applied.append({"object": target["id"], "property": "asset", "status": "provided"})
        elif asset.get("status") == "required-but-missing":
            missing.append(oid)
            if target:
                target["asset"] = None
                target["asset_status"] = "required-but-missing"
                target["asset_provenance"] = {"source": "placeholder", "for": "primary-visual"}
                applied.append({"object": target["id"], "property": "asset", "status": "placeholder"})

    model["content_model"] = content_model
    return model, {
        "applied": applied,
        "missing_required": missing,
        "complete": len(missing) == 0,
        "policy": "fixture sample content is never used as a substitute for missing required user content",
    }
