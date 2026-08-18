#!/usr/bin/env python3
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dam_experiment.brief import interpret_brief
from dam_experiment.create import create_from_text
from dam_experiment.generate import generate_from_files
from dam_experiment.semantic_visual import evaluate_semantic_overlay, load_semantic_evidence
from dam_experiment.visual_analyzer import analyze_image


def _add_asset_analysis_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--analyze-assets", action="store_true", help="Analyze bound local image assets with the optional Pillow visual analyzer")
    parser.add_argument("--asset-root", help="Base directory used to resolve relative asset paths")
    parser.add_argument("--semantic-evidence", help="Provider-neutral semantic evidence JSON for the primary visual")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="dam", description="Experimental Design Abstraction Model CLI")
    sub = p.add_subparsers(dest="command", required=True)

    b = sub.add_parser("brief", help="Interpret natural-language direction into a Creative Brief")
    b.add_argument("input", help="Natural-language text, or path to a UTF-8 text file")
    b.add_argument("--output", help="Write brief JSON to this path")

    c = sub.add_parser("create", help="Create design candidates directly from natural-language direction")
    c.add_argument("input", help="Natural-language text, or path to a UTF-8 text file")
    c.add_argument("--fixture", default=str(ROOT / "examples/a4-event-flyer/base.json"))
    c.add_argument("--patterns", default=str(ROOT / "knowledge/patterns"))
    c.add_argument("--output", default=str(ROOT / "output/dam-create"))
    c.add_argument("--top-k", type=int, default=3)
    c.add_argument("--no-repair", action="store_true")
    c.add_argument("--propose-content", action="store_true", help="Allow conservative creative-content proposals; factual fields remain unresolved")
    _add_asset_analysis_args(c)

    g = sub.add_parser("generate", help="Generate SVG candidates from a Creative Brief")
    g.add_argument("brief", help="Path to brief JSON")
    g.add_argument("--fixture", default=str(ROOT / "examples/a4-event-flyer/base.json"))
    g.add_argument("--patterns", default=str(ROOT / "knowledge/patterns"))
    g.add_argument("--output", default=str(ROOT / "output/dam-generate"))
    g.add_argument("--top-k", type=int, default=3)
    g.add_argument("--no-repair", action="store_true")
    _add_asset_analysis_args(g)

    a = sub.add_parser("analyze-visual", help="Analyze one image as pixel evidence for a visual slot")
    a.add_argument("image", help="Image file path")
    a.add_argument("--target-aspect-ratio", type=float)
    a.add_argument("--overlay-region", action="append", default=[], help="id,x,y,width,height in normalized 0..1 coordinates; repeatable")
    a.add_argument("--output", help="Write evidence JSON to this path")

    s = sub.add_parser("analyze-semantic", help="Evaluate semantic evidence against proposed overlay regions")
    s.add_argument("evidence", help="Semantic evidence JSON")
    s.add_argument("--overlay-region", action="append", default=[], help="id,x,y,width,height in normalized 0..1 coordinates; repeatable")
    s.add_argument("--output", help="Write semantic analysis JSON to this path")
    return p


def _brief_input(value: str) -> str:
    path = Path(value)
    if path.exists() and path.is_file():
        return path.read_text(encoding="utf-8").strip()
    return value


def _overlay_regions(values: list[str]) -> list[dict]:
    regions = []
    for value in values:
        parts = [p.strip() for p in value.split(",")]
        if len(parts) != 5:
            raise ValueError("--overlay-region expects id,x,y,width,height")
        regions.append({"id": parts[0], "x": float(parts[1]), "y": float(parts[2]), "width": float(parts[3]), "height": float(parts[4])})
    return regions


def _print_generation_summary(result: dict, output: str) -> None:
    print(json.dumps({
        "output": output,
        "content_projection": result.get("content_projection", {}),
        "candidates": [
            {
                "rank": c["rank"],
                "pattern": c["pattern"]["pattern_id"],
                "retrieval_score": c["pattern"]["retrieval_score"],
                "file": c["file"],
                "visual_analysis_status": (c.get("visual_analysis") or {}).get("status"),
                "semantic_analysis_status": (c.get("semantic_analysis") or {}).get("status", "evaluated" if c.get("semantic_analysis") else None),
                "visual_risks": (c.get("visual_critique") or {}).get("risks", []),
                "unresolved_unknowns": c["unresolved_unknowns"],
            }
            for c in result["candidates"]
        ],
    }, ensure_ascii=False, indent=2))


def _write_or_print(result: dict, output: str | None) -> None:
    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if output:
        out = Path(output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload + "\n", encoding="utf-8")
    print(payload)


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "brief":
        result = interpret_brief(_brief_input(args.input))
        _write_or_print(result, args.output)
        return 0

    if args.command == "create":
        result = create_from_text(
            _brief_input(args.input), args.fixture, args.patterns, args.output,
            top_k=args.top_k, repair=not args.no_repair,
            propose_content=args.propose_content,
            analyze_assets=args.analyze_assets, asset_root=args.asset_root,
            semantic_evidence_path=args.semantic_evidence,
        )
        _print_generation_summary(result, args.output)
        return 0

    if args.command == "generate":
        result = generate_from_files(
            args.brief, args.fixture, args.patterns, args.output,
            top_k=args.top_k, repair=not args.no_repair,
            analyze_assets=args.analyze_assets, asset_root=args.asset_root,
            semantic_evidence_path=args.semantic_evidence,
        )
        _print_generation_summary(result, args.output)
        return 0

    if args.command == "analyze-visual":
        result = analyze_image(
            args.image,
            overlay_regions=_overlay_regions(args.overlay_region),
            target_aspect_ratio=args.target_aspect_ratio,
        )
        _write_or_print(result, args.output)
        return 0

    if args.command == "analyze-semantic":
        result = evaluate_semantic_overlay(
            load_semantic_evidence(args.evidence),
            _overlay_regions(args.overlay_region),
        )
        _write_or_print(result, args.output)
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
