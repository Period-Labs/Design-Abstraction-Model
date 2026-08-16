from __future__ import annotations
import json
from copy import deepcopy
from pathlib import Path
from typing import Any

from .content import apply_content_model
from .critics import critique_pattern
from .engine import load_model
from .group_placement_repair import repair_overlay_group_placement
from .knowledge import load_patterns, retrieve_patterns
from .projection import project_pattern
from .rendering import render_svg_layered
from .repair import critic_guided_repair
from .semantic_visual import evaluate_semantic_overlay, load_semantic_evidence
from .text_placement import recommend_text_placement
from .visual import build_image_analysis_request, build_visual_plan, critique_visual_plan


def _pattern_map(patterns: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {p["id"]: p for p in patterns}


def _apply_brief_constraints(brief: dict[str, Any], fixture: dict[str, Any]) -> dict[str, Any]:
    model = deepcopy(fixture)
    constraints = model.setdefault("constraints", [])
    requirements = model.setdefault("evaluation_requirements", [])
    role_to_object = {o.get("semantic_role"): o.get("id") for o in model.get("objects", []) if o.get("semantic_role") and o.get("id")}

    for item in brief.get("constraints", []):
        ctype = item.get("type")
        if ctype == "preserve-date" and role_to_object.get("event-date"):
            constraints.append({"type": "preserve-property", "object": role_to_object["event-date"], "property": "content", "hard": True, "source": "creative-brief"})
        elif ctype == "preserve-venue" and role_to_object.get("venue"):
            constraints.append({"type": "preserve-property", "object": role_to_object["venue"], "property": "content", "hard": True, "source": "creative-brief"})
        elif ctype == "must-remain-legible":
            requirements.append({"type": "legibility", "targets": ["event-date", "venue"], "source": "creative-brief", "status": "requires-evaluation"})

    model["brief_constraints_applied"] = {
        "source_constraints": brief.get("constraints", []),
        "hard_constraints_added": [c for c in constraints if c.get("source") == "creative-brief"],
        "evaluation_requirements_added": [r for r in requirements if r.get("source") == "creative-brief"],
    }
    return model


def _resolve_asset_path(value: str, asset_root: str | Path | None) -> Path:
    path = Path(value)
    if path.is_absolute() or asset_root is None:
        return path
    return Path(asset_root) / path


def _analyze_bound_asset(visual_plan: dict[str, Any], projected: dict[str, Any], asset_root: str | Path | None) -> dict[str, Any]:
    binding = visual_plan.get("binding", {})
    value = binding.get("asset")
    if not value:
        return {"status": "not-bound", "evidence": None}

    path = _resolve_asset_path(str(value), asset_root)
    if not path.exists():
        return {"status": "file-not-found", "path": str(path), "evidence": None}

    request = build_image_analysis_request(projected)
    try:
        from .visual_analyzer import analyze_image
        evidence = analyze_image(
            path,
            overlay_regions=request.get("overlay_regions", []),
            target_aspect_ratio=request.get("target_aspect_ratio"),
        )
        return {"status": "analyzed", "path": str(path), "request": request, "evidence": evidence}
    except RuntimeError as exc:
        return {"status": "dependency-unavailable", "path": str(path), "error": str(exc), "request": request, "evidence": None}
    except Exception as exc:
        return {"status": "analysis-failed", "path": str(path), "error": f"{type(exc).__name__}: {exc}", "request": request, "evidence": None}


def _merge_semantic_critique(visual_critique: dict[str, Any], semantic_analysis: dict[str, Any] | None) -> dict[str, Any]:
    merged = deepcopy(visual_critique)
    if not semantic_analysis:
        return merged
    resolved = set(semantic_analysis.get("resolved_axes", []))
    if resolved:
        merged["unknowns"] = [u for u in merged.get("unknowns", []) if u.get("type") not in resolved]
    merged.setdefault("observations", []).extend(semantic_analysis.get("observations", []))
    merged.setdefault("risks", []).extend(semantic_analysis.get("risks", []))
    merged["semantic_safe_regions"] = semantic_analysis.get("safe_regions")
    merged["semantic_provider"] = semantic_analysis.get("provider")
    return merged


def generate_from_brief(
    brief: dict[str, Any],
    fixture: dict[str, Any],
    patterns: list[dict[str, Any]],
    *,
    top_k: int = 3,
    repair: bool = True,
    analyze_assets: bool = False,
    asset_root: str | Path | None = None,
    semantic_evidence: dict[str, Any] | None = None,
) -> dict[str, Any]:
    content_model = brief.get("content_model", {})
    content_fixture, content_trace = apply_content_model(fixture, content_model)
    constrained_fixture = _apply_brief_constraints(brief, content_fixture)
    ranked = retrieve_patterns(brief, patterns, top_k=top_k)
    patterns_by_id = _pattern_map(patterns)
    candidates = []

    for rank, match in enumerate(ranked, start=1):
        pattern = patterns_by_id[match["pattern_id"]]
        visual_plan = build_visual_plan(brief, content_model, pattern["id"])
        projected, projection_trace = project_pattern(constrained_fixture, pattern["id"])
        projected["visual_plan"] = visual_plan
        analysis_request = build_image_analysis_request(projected)

        visual_analysis = {"status": "not-requested", "evidence": None}
        if analyze_assets:
            visual_analysis = _analyze_bound_asset(visual_plan, projected, asset_root)
        visual_critique = critique_visual_plan(visual_plan, visual_analysis.get("evidence"))
        if analyze_assets and visual_analysis.get("status") not in {"analyzed", "not-bound"}:
            visual_critique.setdefault("unknowns", []).append({
                "type": "pixel-evidence",
                "status": visual_analysis.get("status"),
                "detail": visual_analysis.get("error") or visual_analysis.get("path"),
            })

        semantic_analysis = None
        if semantic_evidence is not None:
            try:
                semantic_analysis = evaluate_semantic_overlay(semantic_evidence, analysis_request.get("overlay_regions", []))
                visual_critique = _merge_semantic_critique(visual_critique, semantic_analysis)
            except Exception as exc:
                semantic_analysis = {"status": "analysis-failed", "error": f"{type(exc).__name__}: {exc}"}
                visual_critique.setdefault("unknowns", []).append({"type": "semantic-evidence", "status": "analysis-failed", "detail": semantic_analysis["error"]})

        placement_candidates = None
        pixel_evidence = visual_analysis.get("evidence")
        semantic_for_placement = semantic_analysis if semantic_analysis and "safe_regions" in semantic_analysis else None
        if pixel_evidence or semantic_for_placement:
            placement_candidates = recommend_text_placement(pixel_evidence, semantic_for_placement)

        placement_repair = None
        placement_model = deepcopy(projected)
        if repair and placement_candidates and pattern["id"] == "poster-visual-overlay":
            def pixel_evaluator(candidate_model: dict[str, Any]):
                if not analyze_assets:
                    return None
                analyzed = _analyze_bound_asset(visual_plan, candidate_model, asset_root)
                return analyzed.get("evidence") if analyzed.get("status") == "analyzed" else None

            placement_repair = repair_overlay_group_placement(
                projected,
                visual_plan,
                placement_candidates,
                semantic_evidence=semantic_evidence,
                pixel_evaluator=pixel_evaluator if analyze_assets else None,
                object_ids=["headline", "date"],
            )
            placement_model = placement_repair["model"]

        initial_critique = critique_pattern(pattern, placement_model)
        repair_result = None
        final_model = deepcopy(placement_model)
        final_critique = initial_critique
        if repair:
            repair_result = critic_guided_repair(pattern, placement_model)
            final_model = repair_result["model"]
            final_critique = repair_result["after_critique"]

        final_visual_analysis = visual_analysis
        final_semantic_analysis = semantic_analysis
        final_visual_critique = visual_critique
        if placement_repair and placement_repair.get("applied"):
            final_eval = placement_repair["final_evaluation"]
            final_visual_critique = final_eval["critique"]
            final_semantic_analysis = final_eval.get("semantic_analysis")
            if analyze_assets:
                final_visual_analysis = _analyze_bound_asset(visual_plan, placement_model, asset_root)

        svg = render_svg_layered(final_model)
        candidates.append({
            "rank": rank,
            "pattern": match,
            "visual_plan": visual_plan,
            "visual_analysis": final_visual_analysis,
            "semantic_analysis": final_semantic_analysis,
            "text_placement_candidates": placement_candidates,
            "text_placement_repair": placement_repair,
            "visual_critique": final_visual_critique,
            "projection": projection_trace,
            "initial_critique": initial_critique,
            "repair": repair_result,
            "final_critique": final_critique,
            "model": final_model,
            "svg": svg,
        })

    return {
        "brief": brief,
        "content_projection": content_trace,
        "constraint_projection": constrained_fixture.get("brief_constraints_applied", {}),
        "candidates": candidates,
        "policy": {
            "content": "provided content is materialized with provenance; missing factual content is not invented",
            "visual": "pixel and semantic evidence resolve only supported questions; overlay groups are re-evaluated after each trial",
            "retrieval": "contextual-fit ranking only",
            "constraints": "deterministic preservation becomes hard DAM constraints; perceptual requirements remain critic obligations",
            "critique": "pattern-specific diagnostics",
            "repair": "composition-aware placement changes apply only on measured risk reduction while preserving group invariants",
            "selection": "no universal aesthetic score; retain candidate set and evidence",
        },
    }


def write_generation(result: dict[str, Any], output_dir: str | Path) -> dict[str, Any]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    summary = {"brief": result["brief"], "content_projection": result.get("content_projection", {}), "constraint_projection": result.get("constraint_projection", {}), "policy": result["policy"], "candidates": []}

    for c in result["candidates"]:
        pid = c["pattern"]["pattern_id"]
        filename = f'{c["rank"]}-{pid}.svg'
        visual_filename = f'{c["rank"]}-{pid}-visual-plan.json'
        (out / filename).write_text(c["svg"], encoding="utf-8")
        visual_payload = {
            "plan": c["visual_plan"],
            "analysis": c.get("visual_analysis"),
            "semantic_analysis": c.get("semantic_analysis"),
            "text_placement_candidates": c.get("text_placement_candidates"),
            "text_placement_repair": c.get("text_placement_repair"),
            "critique": c["visual_critique"],
        }
        (out / visual_filename).write_text(json.dumps(visual_payload, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
        summary["candidates"].append({
            "rank": c["rank"], "pattern": c["pattern"], "visual_plan": c["visual_plan"], "visual_analysis": c.get("visual_analysis"), "semantic_analysis": c.get("semantic_analysis"), "text_placement_candidates": c.get("text_placement_candidates"), "text_placement_repair": {k: v for k, v in (c.get("text_placement_repair") or {}).items() if k != "model" and k != "trials"}, "visual_critique": c["visual_critique"], "visual_plan_file": visual_filename, "projection": c["projection"], "initial_critique": c["initial_critique"], "repairs": c["repair"]["repairs"] if c["repair"] else [], "unresolved_unknowns": c["repair"]["unresolved_unknowns"] if c["repair"] else [], "final_critique": c["final_critique"], "file": filename,
        })

    (out / "result.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    return summary


def generate_from_files(
    brief_path: str | Path,
    fixture_path: str | Path,
    patterns_dir: str | Path,
    output_dir: str | Path,
    *,
    top_k: int = 3,
    repair: bool = True,
    analyze_assets: bool = False,
    asset_root: str | Path | None = None,
    semantic_evidence_path: str | Path | None = None,
) -> dict[str, Any]:
    brief = json.loads(Path(brief_path).read_text(encoding="utf-8"))
    fixture = load_model(fixture_path)
    patterns = load_patterns(patterns_dir)
    semantic_evidence = load_semantic_evidence(semantic_evidence_path) if semantic_evidence_path else None
    result = generate_from_brief(brief, fixture, patterns, top_k=top_k, repair=repair, analyze_assets=analyze_assets, asset_root=asset_root, semantic_evidence=semantic_evidence)
    return write_generation(result, output_dir)
