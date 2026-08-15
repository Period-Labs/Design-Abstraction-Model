from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from dam_experiment.knowledge import load_patterns, retrieve_patterns

HERE = Path(__file__).resolve().parent


def main() -> None:
    briefs = json.loads((HERE / "briefs.json").read_text(encoding="utf-8"))
    patterns = load_patterns(ROOT / "knowledge/patterns")
    results = {name: retrieve_patterns(brief, patterns, top_k=3) for name, brief in briefs.items()}
    (HERE / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
