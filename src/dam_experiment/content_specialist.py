from __future__ import annotations
from copy import deepcopy
import re
from typing import Any


FACTUAL_ROLES = {"event-date", "venue"}
CREATIVE_ROLES = {"headline", "description"}


def _headline_from_source(text: str) -> str | None:
    """Derive a minimal headline candidate from explicit source wording.

    This is deliberately conservative: it reuses a noun phrase from the source
    rather than inventing facts, offers, dates, claims, or promotional promises.
    """
    patterns = (
        r"([^。\n]{2,40}?イベント)(?:の|を|。|$)",
        r"([^。\n]{2,40}?フェス)(?:の|を|。|$)",
        r"([^。\n]{2,40}?祭り)(?:の|を|。|$)",
    )
    for pattern in patterns:
        m = re.search(pattern, text)
        if m:
            value = m.group(1).strip(" 、。")
            if value:
                return value
    return None


def propose_missing_content(content_model: dict[str, Any], source_text: str, provider: str = "deterministic-source-phrase-v0.1") -> tuple[dict[str, Any], dict[str, Any]]:
    """Propose only content that is safe to derive without fabricating facts.

    Factual fields remain missing. Proposed values are marked `proposed` and
    never promoted to `provided`.
    """
    model = deepcopy(content_model)
    proposals = []
    blocked = []

    for item in model.get("items", []):
        if item.get("status") != "required-but-missing":
            continue
        role = item.get("semantic_role")
        if role in FACTUAL_ROLES:
            blocked.append({"role": role, "reason": "factual-field-requires-authoritative-input"})
            continue
        if role == "headline":
            value = _headline_from_source(source_text)
            if value:
                item["value"] = value
                item["status"] = "proposed"
                item["provenance"] = {
                    "source": "content-specialist",
                    "provider": provider,
                    "basis": "phrase-derived-from-user-source-text",
                }
                proposals.append({"role": role, "value": value, "confidence": 0.65})
            else:
                blocked.append({"role": role, "reason": "insufficient-source-language-for-conservative-proposal"})
        elif role == "description":
            blocked.append({"role": role, "reason": "description-generation-not-enabled-in-conservative-provider"})

    return model, {
        "provider": provider,
        "proposals": proposals,
        "blocked": blocked,
        "policy": "creative proposals remain proposed; factual fields require authoritative input; no fabricated claims",
    }
