# DAM CLI: brief / create v0.1

Status: Experimental  
Date: 2026-08-15

## Purpose

自然言語のデザイン依頼を、直接geometryへ変換せず、まずCreative Briefへ正規化してからDesign Knowledge Retrievalと生成へ接続する。

## Commands

### `dam brief`

自然言語を構造化Creative Briefへ変換する。

```bash
python scripts/dam.py brief \
  "クラフトビールイベントのポスター。写真を印象的に使って、ポスターらしく力強い感じ。日時と場所は必ず読めるようにする。" \
  --output output/brief.json
```

初期Briefは少なくとも次を持つ。

- medium
- intent
- art_direction_cues
- content_conditions
- constraints
- source_text
- interpretation evidence
- confidence
- unresolved items

Interpreterは現在決定的なrule-based implementationである。これは最終方式ではなく、自然言語理解とDAM生成の境界を固定するためのReference Interpreterである。

### `dam create`

自然言語からCreative Briefを作り、そのまま既存の生成pipelineを実行する。

```bash
python scripts/dam.py create \
  "クラフトビールイベントのポスター。写真を印象的に使って、ポスターらしく力強い感じ。日時と場所は必ず読めるようにする。" \
  --output output/beer-poster
```

出力:

```text
output/beer-poster/
├─ brief.json
├─ result.json
├─ 1-<pattern>.svg
├─ 2-<pattern>.svg
└─ ...
```

## Pipeline

```text
Natural-language direction
        ↓
Brief Interpreter
        ↓
Creative Brief
        ↓
Design Knowledge Retrieval
        ↓
Pattern Projection
        ↓
Critic
        ↓
Explainable Repair
        ↓
SVG Candidates + Evidence
```

## Interpretation Policy

Reference Interpreterは未知の意味を推測して埋めない。

- 根拠語句をevidenceとして保存する
- 明示的に認識できなかったTasteやAudience等はunresolvedとして残す
- default inferenceはdefaultであることを記録する
- source_textを保持する

将来LLM/agent-based Interpreterへ交換する場合も、このprovenance / unresolved contractを維持する。

## Current Limitation

自然言語から抽出しているのは主にデザイン意図とPattern Retrievalに必要な情報であり、具体的なCopy、画像Asset、ブランド情報等はまだfixture側に存在する。

したがって現在の `dam create` は「完全な新規デザイン生成」ではなく、**自然言語からDesign Strategyを選択し、既存Content Modelへ適用する最初のend-to-end Reference Implementation**である。
