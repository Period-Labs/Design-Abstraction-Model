#!/usr/bin/env python3
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dam_experiment.generate import generate_from_files


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="dam", description="Experimental Design Abstraction Model CLI")
    sub = p.add_subparsers(dest="command", required=True)

    g = sub.add_parser("generate", help="Generate SVG candidates from a Creative Brief")
    g.add_argument("brief", help="Path to brief JSON")
    g.add_argument("--fixture", default=str(ROOT / "examples/a4-event-flyer/base.json"))
    g.add_argument("--patterns", default=str(ROOT / "knowledge/patterns"))
    g.add_argument("--output", default=str(ROOT / "output/dam-generate"))
    g.add_argument("--top-k", type=int, default=3)
    g.add_argument("--no-repair", action="store_true")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "generate":
        result = generate_from_files(
            args.brief,
            args.fixture,
            args.patterns,
            args.output,
            top_k=args.top_k,
            repair=not args.no_repair,
        )
        print(json.dumps({
            "output": args.output,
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
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
