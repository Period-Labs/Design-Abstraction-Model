# Content Model v0.1

Status: Provisional  
Date: 2026-08-15

## Purpose

DAMのContent Modelは、デザイン対象となる内容を「生成済みコピーの文字列」だけで扱わず、提供済み事実・未提供要件・AI提案を区別して保持する。

## State

各Content item / Asset slotは少なくとも次の状態を取る。

- `provided`: ユーザーまたは信頼できる入力から明示された内容
- `required-but-missing`: 必要だが値が与えられていない
- `proposed`: Copy/Visual specialist等が提案した内容（今後実装）
- `optional`: なくても成立する

`provided` と `proposed` を同一視しない。

## Core Fields

```text
Content Item
├─ id
├─ semantic_role
├─ kind
├─ value
├─ status
└─ provenance

Asset Slot
├─ id
├─ semantic_role
├─ kind
├─ value/reference
├─ status
└─ provenance
```

## Provenance

値の出所を保持する。

例:

```json
{
  "semantic_role": "event-date",
  "value": "8月29日 11:00",
  "status": "provided",
  "provenance": {
    "source": "user",
    "evidence": ["日時：8月29日 11:00"]
  }
}
```

これにより、局所修正・Copy生成・Critiqueの際に「変更してよい提案」と「事実として保持すべき情報」を分離できる。

## Current Natural-language Extraction

初期Interpreterは決定的ルールで次を抽出する。

- headline
- event-date
- venue
- description
- primary visual asset slot
- audienceの限定的なカテゴリ

曖昧な自然言語から値を創作しない。抽出できない必須項目は`required-but-missing`とする。

このInterpreterは最終形ではなく交換可能なadapterである。将来LLM interpreterを使用する場合も、出力は同じContent Model contractへ正規化する。

## Relationship to Design Model

```text
Natural Language / Structured Input
          ↓
      Content Model
          ↓
 semantic roles / requirements
          ↓
   DAM structural fixture
          ↓
 Design Knowledge Pattern
          ↓
 Composition / Expression
```

ContentはComposition Strategyより前に確定・不足判定される。

## Open Questions

- Copy specialistが`proposed`を作る際のprovenanceとconfidence
- 事実情報とmarketing copyの境界
- 複数言語コピー
- asset search / generationのprovenance
- logo / brand assetsのhard preserve
- audienceをどこまでContent Modelに置き、Contextへ分離するか
