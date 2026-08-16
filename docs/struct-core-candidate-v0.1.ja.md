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

### Relation boundary

`classify_struct_relations()` を追加し、Relationを以下へ分離できることを確認した。

- internal: 参照ObjectがすべてStruct member
- external: Struct memberと非memberをまたぐ
- unrelated: Struct memberを参照しない

Struct移動ではinternal relationを保存対象とし、external relationを再評価対象としてtraceへ残す。Image + Captionでは `photo-caption-gap` がinternal、`caption-footer-gap` がexternalとして分離された。

### Member edit conflict

`guarded_member_geometry_edit()` を追加した。Struct memberの個別geometry編集を仮適用し、現在実行可能なStruct invariantを壊す場合は変更を拒否する。

暫定ポリシーは以下とする。

> Struct内部relationを破るObject単独編集は暗黙に適用しない。Struct全体の変換、または将来の明示的recompose/dissolve操作を要求する。

これはStructが単なる選択グループではなく、編集境界を持つことを示す。

## Current Implementation

`src/dam_experiment/structs.py`

- `capture_struct()`
- `move_struct()`
- `validate_struct_preservation()`
- `classify_struct_relations()`
- `guarded_member_geometry_edit()`

Tests:

- `tests/test_structs.py`
- `tests/test_struct_relation_boundary.py`
- `tests/test_struct_member_edit_guard.py`

現時点ではgeometry relationのみを実行可能な形で検証している。semantic relationやhierarchy relationはschema上の候補であり、まだ全てをValidatorが実装しているわけではない。

## Decision Threshold

Core採用に向けた確認状況:

- [x] 3種類以上の異なる構成で同じ抽象化が有効
- [ ] nested Structが必要か
- [x] Struct内部relationと外部relationを分離できるか
- [x] Struct変換とObject個別修正の競合ルールを暫定定義できるか
- [ ] HTML / motion等、紙以外のmediumでも同概念が成立するか

複数構成・relation boundary・編集競合まで同じ抽象化で説明できたため、Core候補としての根拠はかなり強まった。一方、nested Structとcross-medium applicabilityが未検証のため、現時点では `Provisional / Core Candidate` を維持する。
