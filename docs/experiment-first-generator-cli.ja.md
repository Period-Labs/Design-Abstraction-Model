# Experiment: First Generator CLI

Status: Experimental  
Date: 2026-08-15

## Purpose

これまで個別に検証してきた DAM の Research / Knowledge / Projection / Critic / Repair / Renderer を、一つの生成ツールフローへ統合する。

初期CLIは GUI を持たない。目的は操作性ではなく、Creative Brief から編集可能な成果物候補まで一貫して生成できることを確認することである。

## Command

```bash
python scripts/dam.py generate examples/briefs/visual-first.json \
  --fixture examples/a4-event-flyer/base.json \
  --patterns knowledge/patterns \
  --output output/visual-first
```

## Pipeline

```text
Creative Brief JSON
      ↓
Design Knowledge Retrieval
      ↓
Top-k Pattern candidates
      ↓
Pattern Projection
      ↓
DAM candidate states
      ↓
Pattern-specific Critic
      ↓
Explainable Repair
      ↓
Re-critique
      ↓
Layer-aware SVG Renderer
      ↓
SVG candidates + result.json
```

## Output Contract

Output directoryには候補ごとのSVGと `result.json` を生成する。

`result.json` は少なくとも次を保持する。

- Brief
- retrieval rank / score / match breakdown
- applied Pattern
- Projection trace
- Critique before repair
- applied repairs
- unresolved unknowns
- Critique after repair
- generated file

これにより生成物だけでなく「なぜこの候補が生成され、何が問題で、何を修正したか」を追跡可能にする。

## Selection Policy

CLIは現段階では単一の「最終デザイン」を自動決定しない。

Pattern Retrieval Score、Pattern-specific Critic Profile Score、Human Preferenceは意味の異なるEvidenceであるため、一つの普遍的 aesthetic score に統合しない。

初期CLIの成果は **ranked candidate set** とする。

## Unknown Policy

実画像のpixel/color情報が無い状態でOverlay textの可読性を判定する等、Evidenceが不足する評価は `unknown` のまま保持する。

CLIはunknownを成功扱いにも失敗扱いにも変換しない。将来的には、追加解析器・Vision Critic・Human Review等へ引き渡す。

## Significance

このCLIにより、DAMは次の段階へ移行する。

- Before: Design Model / 実験用個別処理
- After: BriefからDesign Knowledgeを利用して成果物候補を作る生成ツール

まだ生成品質を目的とした製品ではないが、最終成果物として想定する生成ツールの最初の縦断実装である。
