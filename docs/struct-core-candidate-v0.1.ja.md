# Struct Core Candidate v0.1

Status: Provisional / Core Candidate  
Date: 2026-08-17

## Observation

複数Objectを一つの構成単位として再配置する実験で、同じ性質が3種類の異なる構成に現れた。

1. Poster Overlay: Headline + Date
2. Image + Caption
3. Brand Lockup: Logo mark + Wordmark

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

### Semantic / Functional Role

ObjectやStructが担う意味・機能。例: headline, caption, CTA, price, navigation。

CTAはこの層に属し、CTAというrole自体をStructとはみなさない。CTAを含む複数要素が、独立して保持すべき構成関係を持つ場合に限り、そのまとまりが別途Structになり得る。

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

### Logo mark + Wordmark

Logo markとWordmarkは、媒体上の役割とは別に、相対位置・サイズ・間隔を一体として保持するbrand lockupを形成する。再配置後もその内部関係を維持し、周囲のtagline等はStruct外部要素として独立に扱える。

これにより「3種類以上の異なる構成で同じ抽象化が有効」というCore候補条件は満たした。

### HTML/UI Card cross-medium case

HTML/UIでは絶対座標を保存するのではなく、DOM/レイアウト上の関係を保存する実験を行った。

`Image + Title + Meta` のCard Structを一つのcontainerから別containerへ移動し、以下を保持できることを確認した。

- membersが共通parentへ移る
- member orderが維持される
- 各memberのstyle契約が維持される
- content / asset / semantic role bindingが維持される
- Struct外部のUI要素は変更されない

この結果はStructが紙面のabsolute geometryだけに依存する概念ではなく、mediumごとに保存対象relationを差し替えられる抽象化であることを支持する。

Paper/SVGでは主に `relative-position / member-size / alignment`、HTML/UIでは `common-parent / member-order / member-style / content-role-binding` が内部relationとなる。

したがってStructのCore定義は特定のlayout primitiveを固定せず、**medium-specific relationsを束ねる変換境界**として定義する方が妥当である。

`src/dam_experiment/html_structs.py` と `tests/test_html_structs.py` で再現可能にしている。

### Withdrawn evidence: Price + CTA

Price + CTAは一度Structの第三ケースとして扱ったが、CTAはまずfunctional/semantic roleであり、Structの存在証拠としては分類が不十分だったため撤回した。この修正はStructとRoleを混同しないための反証として保持する。

## Current Implementation

`src/dam_experiment/structs.py`

- `capture_struct()`
- `move_struct()`
- `validate_struct_preservation()`
- `classify_struct_relations()`
- `guarded_member_geometry_edit()`

HTML/UI cross-medium実験:

`src/dam_experiment/html_structs.py`

- `capture_html_struct()`
- `move_html_struct()`
- `validate_html_struct_preservation()`

現時点ではpaper/SVGはgeometry relation、HTML/UIはDOM/order/style relationを中心に実行可能な形で検証している。semantic relationやhierarchy relationはschema上の候補であり、まだ全てをValidatorが実装しているわけではない。

Struct内部relationと外部relationは分離して扱う。Struct-level transformは内部relationを保存し、Struct外部へ接続するrelationは変換後の再解決対象とする。

Object個別編集は、Structのpreserved relationを破壊しない場合のみ許可する暫定ルールとする。relationを破壊する変更が必要な場合は、Struct自体の再定義またはStruct-level transformとして扱う。

## Decision Threshold

Core採用に向けた確認状況:

- [x] 3種類以上の異なる構成で同じ抽象化が有効
- [ ] nested Structが必要か
- [x] Struct内部relationと外部relationを分離できるか
- [x] Struct変換とObject個別修正の競合ルールを定義できるか（暫定）
- [x] HTML / UIで紙以外のmediumでも同概念が成立
- [ ] motion/time-based mediumでも同概念が成立するか

HTML/UIまでcross-medium applicabilityが確認できたため、StructをCoreへ昇格する根拠はかなり強くなった。ただしnested Structとtime-based mediumは未検証なので、現時点では `Provisional / Core Candidate` を維持する。
