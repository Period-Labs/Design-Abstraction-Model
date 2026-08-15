#!/usr/bin/env python3
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dam_experiment.engine import (
    load_model, save_model, render_svg, revise_copy,
    increase_visual_prominence, validate, evaluate,
)


def main():
    p = argparse.ArgumentParser(description="DAM v0.1 experimental CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("render")
    r.add_argument("model")
    r.add_argument("--out", required=True)

    c = sub.add_parser("revise-copy")
    c.add_argument("model")
    c.add_argument("object_id")
    c.add_argument("content")
    c.add_argument("--out", required=True)
    c.add_argument("--diff")

    v = sub.add_parser("prominence")
    v.add_argument("model")
    v.add_argument("object_id")
    v.add_argument("--factor", type=float, default=1.08)
    v.add_argument("--out", required=True)
    v.add_argument("--diff")

    a = sub.add_parser("validate")
    a.add_argument("model")

    e = sub.add_parser("evaluate")
    e.add_argument("model")

    args = p.parse_args()
    model = load_model(args.model)

    if args.cmd == "render":
        Path(args.out).write_text(render_svg(model), encoding="utf-8")
    elif args.cmd == "revise-copy":
        revised, record = revise_copy(model, args.object_id, args.content)
        save_model(revised, args.out)
        if args.diff:
            Path(args.diff).write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    elif args.cmd == "prominence":
        revised, record = increase_visual_prominence(model, args.object_id, args.factor)
        save_model(revised, args.out)
        if args.diff:
            Path(args.diff).write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    elif args.cmd == "validate":
        errors = validate(model)
        if errors:
            print("\n".join(errors))
            raise SystemExit(1)
        print("OK")
    elif args.cmd == "evaluate":
        print(json.dumps(evaluate(model), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
