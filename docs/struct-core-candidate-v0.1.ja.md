# Struct Core Candidate v0.1

Status: Provisional / Core Candidate  
Date: 2026-08-16

## Observation

複数Objectを一つの構成単位として再配置する実験で、同じ性質が3種類の異なる構成に現れた。

1. Poster Overlay: Headline + Date
2. Image + Caption
3. Commerce Action Block: Price + CTA

いずれも、単なる複数選択ではなく、変換後も維持すべき内部関係を持つ。

- relative position / gap
- alignment
- member size
- hierarchy / role relationship
- reading or dependency order
- content / asset preservation

この性質はObject単体でもPage-level Composition Strategyでもなく、中間粒度の再利用可能な構成単位を必要とすることを示す。

## Provisional Definition

Structは、**複数Objectと、それらの間で変換後も保持または評価すべき関係を束ねる構成単位**とする。

```json
{
  "id": "image-caption",
  "kind": "struct",
  "members": ["photo", "caption"],
  "anchor": "photo",
  "preserved_relations": [
    "relative-position",
    "member-size",
    "caption-follows-image"
  ]
}
```

## Distinction

### Object

単一の視覚/意味要素。

### Relation

Object間の一つの関係。例: gap, alignment, reading sequence。

### Struct

複数Objectと複数Relationを一つの意味ある構成単位として束ね、変換境界を持つ。

### Composition Strategy

Page/Screenレベルで複数Struct/Object/Regionの配置原理を決める。

### Design Knowledge Pattern

Intent / Context / Applicability / Trade-off / Evidenceを含み、Composition StrategyやStructの選択・適用を支援する知識単位。

## Evidence

### Overlay message group

Headline + Dateを個別に移動すると、相対間隔・alignment・reading relationが崩れる可能性がある。Group repairではこれらを保存して再配置することで構成を維持できた。

### Image + Caption

画像とキャプションを一体として移動する実験でも、画像asset、caption copy、内部距離、左揃え、member sizeを保持する必要が再現した。

### Price + CTA

価格表示とCTAを行動誘導ブロックとして移動する実験でも、価格→行動の順序、相対距離、member size、copyを保持する必要が再現した。周囲のlegal noteはStruct外部要素として変更されなかった。

これにより「3種類以上の異なる構成で同じ抽象化が有効」というCore候補条件は満たした。

`tests/test_structs.py` は、Struct移動後の内部relation保存、relation破壊の検出、Struct外部Objectの非変更を検証する。

## Current Implementation

`src/dam_experiment/structs.py`

- `capture_struct()`
- `move_struct()`
- `validate_struct_preservation()`

現時点ではgeometry relationのみを実行可能な形で検証している。semantic relationやhierarchy relationはschema上の候補であり、まだ全てをValidatorが実装しているわけではない。

## Decision Threshold

Core採用に向けた確認状況:

- [x] 3種類以上の異なる構成で同じ抽象化が有効
- [ ] nested Structが必要か
- [ ] Struct内部relationと外部relationを分離できるか
- [ ] Struct変換とObject個別修正の競合ルールを定義できるか
- [ ] HTML / motion等、紙以外のmediumでも同概念が成立するか

3ケースで再現したためCore候補としての根拠は強まったが、変換境界とcross-medium applicabilityが未検証のため、現時点では引き続き `Provisional / Core Candidate` とする。
