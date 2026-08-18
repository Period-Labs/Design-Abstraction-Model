# Natural-language Create Reference Experiment

Status: Experimental

## Goal

普通の日本語デザイン依頼から、Creative Briefを介してDesign Knowledge RetrievalとSVG候補生成まで通す。

## Input

`input.txt`

## Run

```bash
python scripts/dam.py create experiments/natural-language-create/input.txt \
  --output experiments/natural-language-create/output
```

## Expected flow

```text
Natural language
→ brief.json
→ Pattern retrieval
→ Brief constraint projection
→ Composition projection
→ Critic / Repair
→ SVG candidates + result.json
```

## What this experiment validates

- 自然言語が直接geometryへ変換されない
- Interpretation evidence / unresolvedを保持する
- 「日時・場所を必ず読める」はcontent preserveとlegibility requirementへ分離される
- visual-first briefではPoster / Visual Overlayが上位候補になる

## Current limitation

Copy、画像Asset、Audience等を自然言語から完全にContent Model化する段階にはまだ到達していない。現在は既存A4 fixtureへDesign Strategyを適用するReference Experimentである。
