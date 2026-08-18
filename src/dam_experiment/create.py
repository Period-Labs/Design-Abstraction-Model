from __future__ import annotations
import json
from pathlib import Path
from typing import Any

from .brief import interpret_brief
from .content_specialist import propose_missing_content
from .engine import load_model
from .generate import generate_from_brief, write_generation
from .knowledge import load_patterns
from .semantic_visual import load_semantic_evidence


def create_from_text(
    text: str,
    fixture_path: str | Path,
    patterns_dir: str | Path,
    output_dir: str | Path,
    *,
    top_k: int = 3,
    repair: bool = True,
    propose_content: bool = False,
    analyze_assets: bool = False,
    asset_root: str | Path | None = None,
    semantic_evidence_path: str | Path | None = None,
) -> dict[str, Any]:
    """Natural-language entrypoint for the experimental DAM generator."""
    brief = interpret_brief(text)
    proposal_trace = None
    if propose_content:
        completed, proposal_trace = propose_missing_content(brief["content_model"], text)
        brief["content_model"] = completed
        brief["content_specialist"] = proposal_trace

    fixture = load_model(fixture_path)
    patterns = load_patterns(patterns_dir)
    semantic_evidence = load_semantic_evidence(semantic_evidence_path) if semantic_evidence_path else None
    result = generate_from_brief(
        brief,
        fixture,
        patterns,
        top_k=top_k,
        repair=repair,
        analyze_assets=analyze_assets,
        asset_root=asset_root,
        semantic_evidence=semantic_evidence,
    )
    summary = write_generation(result, output_dir)
    out = Path(output_dir)
    (out / "brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=2), encoding="utf-8")
    if proposal_trace is not None:
        (out / "content-proposals.json").write_text(json.dumps(proposal_trace, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary
