# Semantic Visual Evidence v0.1

Status: Provisional  
Date: 2026-08-16

## Purpose

DAMのVisual Analyzerがpixel evidenceだけでは解決できない、主要被写体・顔・商品・ロゴ等と文字領域の意味的衝突を扱う。

## Boundary

Semantic Visual Analyzerは特定のCV/MLモデルをDAM Coreへ固定しない。

DAMが受け取るのはprovider-neutralなEvidenceである。

```text
Semantic Provider
  ↓
Semantic Evidence
  - normalized region
  - label
  - importance
  - confidence
  - provenance
  ↓
DAM Semantic Evaluator
  ↓
subject-occlusion / semantic-safe-region
```

Provider候補は将来、ローカルCVモデル、クラウドVision API、画像生成モデル由来のmask/attention metadata等を取り得る。

## Evidence schema

各regionは少なくとも以下を持つ。

- `id`
- `label`
- `box: x/y/width/height` (0..1 normalized)
- `importance`
- `confidence`

Evidence全体にはprovider/provenanceを保持する。

## Evaluation

Overlay領域とSemantic Regionのintersectionを求め、以下をDerived Evidenceとして計算する。

- text coverage
- semantic-region coverage
- importance × confidenceを反映したocclusion risk
- coarse semantic-safe grid

ここでのrisk thresholdは実験用であり、普遍的なデザイン規則ではない。

## Resolved / unresolved

Semantic Evidenceが存在する場合、`subject-occlusion` は単なるunknownから観測/riskへ昇格できる。

ただし以下は引き続き別Evidenceが必要である。

- glyph-level legibility
- photographic crop quality
- exact segmentation境界
- gaze / attention sequence
- aesthetic balance
- design intentとの総合適合

## Text-safe-region

Text-safe-regionはSemantic-safeだけでは決定しない。

今後は同一座標系で以下を統合する。

```text
Pixel Negative Space
+ Text Contrast
+ Semantic Safe Score
+ Composition Intent
+ Typography footprint
+ Pattern constraints
        ↓
Text Placement Candidate
```

## Principle

Semantic detectorの出力をGround Truthとして扱わない。provider、confidence、Evidence種別を保持し、CriticがどのEvidenceに基づいて判断したか追跡可能にする。
