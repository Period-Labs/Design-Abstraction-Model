# Text Placement Repair v0.1

Status: Provisional / Experimental  
Date: 2026-08-16

## Purpose

Visual Analyzer / Semantic Visual Evidenceが検出した問題を、単なる警告で終わらせずDAMのApplied Stateへ安全に戻す最小repair loopを定義する。

## Decision

Text Placement Candidateは直接採用しない。

1. baseline DAMを評価する
2. candidate placementを同じbaselineから試す
3. text geometryのpositionだけを変更する
4. Pixel / Semantic Evidenceを候補位置で再取得する
5. Visual Criticを再実行する
6. baselineよりplacement-specific riskが減少した場合だけ採用する

Copy、Typography、Assetはこのrepairでは変更しない。

## Local Repair Utility

v0.1では以下をplacement-specific riskとして比較する。

- subject-occlusion
- overlay-legibility
- overlay-complexity

このutilityは候補間の局所比較にのみ使う。デザイン品質、美しさ、Pattern全体の優劣を表すスコアではない。

Text Placement Candidate側のcomparison scoreは、riskが同等な候補間のtie-breakにのみ使う。

## Pipeline

```text
Pattern Projection
      ↓
Initial overlay geometry
      ↓
Pixel + Semantic Evidence
      ↓
Text Placement Candidate
      ↓
Trial geometry
      ↓
Re-analyze pixel region / semantic overlap
      ↓
Visual Critic
      ↓
Risk decreased?
  yes → Applied State
  no  → Baseline preserved
```

## Provenance

採用されたgeometry変更には `evidence-guided-text-placement` provenanceを残し、before/after、候補cell、candidate scoreを保持する。

## Current Limits

- Headlineのみ
- positionのみ。size / width / font / copyは変更しない
- coarse placement grid
- cover-crop transform未実装
- Semantic Evidence providerの精度はDAM外部責務
- 複数overlay要素の同時最適化は未実装

## Next

次段階ではHeadline単体から、Headline + Date等のoverlay groupへ拡張し、grouping / hierarchy / reading orderを維持したまま移動できるComposition-aware repairを検証する。
