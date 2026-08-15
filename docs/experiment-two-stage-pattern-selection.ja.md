# Experiment: Two-stage Pattern Selection

Status: Experimental  
Date: 2026-08-15

## Purpose

Design Knowledge retrievalの順位をそのまま最終採用せず、Patternを現在のDAMへProjectionした後のDerived Visual Stateを再評価する二段階選択を検証する。

## Model

```text
Brief
  ↓
Knowledge Retrieval
  ↓
Top-k Patterns
  ↓
Projection
  ↓
Derived Visual State
  ↓
Hard Validation + Intent-specific Critic
  ↓
Re-ranking
```

## Result

### Visual-first

Poster / Visual Overlay がRetrievalとProjection後評価の両方で強く、最終1位となった。

現在のDerived Stateでは、primary visualのcanvas占有率とheadline/dateがprimary visual上に統合されている割合を観測している。

### Information-first

Editorialが最終1位となったが、重要な問題が見つかった。

現在のinformation-first Criticは、平均text region幅とtext/text collisionの少なさを主に見ているため、Poster OverlayとHero Dominantにも `intent_projection_fit = 1.0` を与えた。

Editorialが勝った主因はKnowledge Retrieval側の高い文脈適合度であり、Projection後CriticがEditorialの情報設計上の優位性を十分に認識した結果ではない。

## Finding

これはCriticの不足を明確に示す反証である。

Information-first評価には少なくとも次が必要になる可能性がある。

- semantic groups と visual regions の対応
- reading sequence の連続性
- information density per region
- headline / date / body / venue のhierarchy separation
- line length / measure
- text block fragmentation
- overlayによるlegibility risk
- grouping proximity / separation
- semantic importance と allocated visual space の対応

単純な「広いtext box」「collisionがない」では情報デザイン品質を表せない。

## Architectural Consequence

Criticは一個の汎用評価器ではなく、IntentやPatternに応じて評価軸を組み替える必要がある。

```text
Core Validator
+
General Derived Metrics
+
Intent-specific Critic
+
Pattern-specific Risk Checks
```

という構成を次の候補とする。

またDesign Knowledge Pattern自身が `evaluation_axes` と `tradeoffs` を持つため、CriticはPatternから必要な評価軸を受け取る構造が自然である。

## Next

Design Knowledge Patternの `evaluation_axes / tradeoffs` を実行可能なCritic profileへ変換する。

最初の対象:

- Poster Overlay: visual focus / message-visual integration / overlay legibility risk
- Editorial: reading order / grouping / information density / measure
- Hero Dominant: visual focus / hierarchy separation / information preservation
