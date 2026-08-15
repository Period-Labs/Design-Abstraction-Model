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

    g = sub.add_parser("generate", help="Generate SVG candidates from a Creative Brief")
    g.add_argument("brief", help="Path to brief JSON")
    g.add_argument("--fixture", default=str(ROOT / "examples/a4-event-flyer/base.json"))
    g.add_argument("--patterns", default=str(ROOT / "knowledge/patterns"))
    g.add_argument("--output", default=str(ROOT / "output/dam-generate"))
    g.add_argument("--top-k", type=int, default=3)
    g.add_argument("--no-repair", action="store_true")
    return p


def _brief_input(value: str) -> str:
    path = Path(value)
    if path.exists() and path.is_file():
        return path.read_text(encoding="utf-8").strip()
    return value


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
                "unresolved_unknowns": c["unresolved_unknowns"],
            }
            for c in result["candidates"]
        ],
    }, ensure_ascii=False, indent=2))


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "brief":
        result = interpret_brief(_brief_input(args.input))
        payload = json.dumps(result, ensure_ascii=False, indent=2)
        if args.output:
            out = Path(args.output)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(payload + "\n", encoding="utf-8")
        print(payload)
        return 0

    if args.command == "create":
        result = create_from_text(
            _brief_input(args.input),
            args.fixture,
            args.patterns,
            args.output,
            top_k=args.top_k,
            repair=not args.no_repair,
            propose_content=args.propose_content,
        )
        _print_generation_summary(result, args.output)
        return 0

    if args.command == "generate":
        result = generate_from_files(
            args.brief,
            args.fixture,
            args.patterns,
            args.output,
            top_k=args.top_k,
            repair=not args.no_repair,
        )
        _print_generation_summary(result, args.output)
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
