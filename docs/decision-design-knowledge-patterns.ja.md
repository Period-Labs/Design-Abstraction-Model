# Decision: Design Knowledge Pattern と Preference Evidence

Status: Accepted  
Date: 2026-08-15

## Decision

DAM の Pattern Library を、単なる構造・レイアウトテンプレート集ではなく、**デザイン課題に対する再利用可能な価値判断を含む Design Knowledge Base** へ発展させる。

Pattern は「この配置を使う」という固定テンプレートではない。少なくとも次を関連づける知識単位とする。

- Design Intent / Problem
- Context / Medium
- Content conditions
- Art Direction / Taste cues
- Composition Strategy
- Applicability
- Trade-offs
- Constraints
- Observed outcomes
- Preference Evidence
- Confidence / evidence level

## Motivation

A4 Composition Strategy 実験では、同一内容に対して Hero dominant / Editorial / Poster overlay の3構成を生成した。

`primary visualを主役にする` という目的に対し、人間評価者は Poster overlay を採用候補と判断した。

この判断は単なる「overlayが好き」という記録ではなく、曖昧な要求に対する一つの再利用可能な価値判断として扱える。

例えば将来、`こんなテイストのポスター`、`写真を主役にしたい`、`視覚的インパクトを強くしたい` といった曖昧な入力から、関連Patternを検索・適用・比較するためのEvidenceとなる。

## Pattern is not Ground Truth

一件の選好を普遍的正解へ昇格させない。

保存するのは次の形式の観測である。

> ある Intent / Context / Content 条件下で、ある evaluator が Pattern A を Pattern B/C より選好した。

複数のObservationを蓄積し、Patternの適用可能性とconfidenceを更新する。

## Knowledge Flow

```text
Ambiguous Art Direction / Intent
        ↓
Interpretation
        ↓
Retrieve relevant Design Patterns
        ↓
Project pattern to current content/context
        ↓
Generate candidates
        ↓
Validator + Critic + Human Evaluation
        ↓
Selection
        ↓
Preference Evidence
        ↓
Design Knowledge Base update
```

## Relationship to Existing DAM

旧 DAM の `Pattern Library` と `Struct` はこの知識層の前身として再評価する。

- Relation: primitiveな要素間関係
- Struct: 複数Relationからなる局所的・再利用可能な関係Pattern候補
- Composition Strategy: ページ/画面レベルの構成方針
- Design Knowledge Pattern: Strategyを含み、Intent・適用条件・trade-off・Evidenceまで保持する知識単位

この階層は今後の実験で再検証する。

## Consequence

DAM Engine は将来的に、Art Directionを直接geometryへ変換するのではなく、Design Knowledge Baseから適合するPattern/Strategyを検索し、現在の素材・制約へprojectionして候補を作る。

CriticだけでなくHuman PreferenceもEvidence sourceとして扱う。ただし評価者固有のTasteを普遍規則へ混入させないため、evaluator/context/provenanceを保持する。
