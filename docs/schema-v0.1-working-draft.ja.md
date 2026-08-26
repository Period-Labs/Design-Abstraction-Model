# DAM v0.1 Working Schema Draft

Status: Working Draft / Not Specification  
Date: 2026-08-15

## Purpose

A4 Reference Case を手動記述するための最小 working schema を置く。

これは DAM v0.1 の確定 schema ではない。Reference Implementation で不足・冗長・誤抽象化を発見するための検証用中間表現である。

## Design Principles

- renderer から独立する
- object だけでなく relation / group / hierarchy を第一級にする
- semantic と visual を分離する
- local revision / preserve / lock を表現できる
- research provenance と confidence を保持できる
- conceptual graph と serialization format を同一視しない

## Top-level

```yaml
dam:
  version: "0.1-working"
  context: {}
  intent: {}
  assets: []
  objects: []
  groups: []
  relations: []
  hierarchies: {}
  constraints: []
  direction: {}
  realization: {}
  evaluation: []
  revisions: []
```

## Context

```yaml
context:
  medium: print
  format: A4
  orientation: portrait
  audience: []
  environment: []
  production:
    color_mode: null
    bleed: null
```

媒体情報は存在するが、媒体固有属性を Core に固定しない。

## Intent

```yaml
intent:
  communication_goal: null
  desired_action: null
  priorities: []
  brief_source: null
```

Intent は render property ではない。

## Assets

外部素材と内容を追跡する。

```yaml
assets:
  - id: product-photo
    kind: image
    source: ./assets/product.jpg
    immutable: true
```

## Objects

addressable な design entity。

```yaml
objects:
  - id: headline
    kind: text
    content: "..."
    semantic_role: headline
    asset_ref: null
```

`kind` と `semantic_role` を分離する。例えば同じ text object でも headline / note / caption / CTA 等を取り得る。

## Groups

複数 object / group が意味的・知覚的まとまりを形成するときに使用する。

```yaml
groups:
  - id: offer-group
    members:
      - offer-value
      - offer-deadline
    semantic_role: promotion
```

Group は単なる DOM wrapper / layer folder ではない。

## Relations

```yaml
relations:
  - id: headline-product-association
    type: semantic-association
    from: headline
    to: product-photo
    strength: high

  - id: offer-below-headline
    type: spatial
    from: offer-group
    to: headline
    predicate: below
```

暫定 type:

- semantic-association
- perceptual-grouping
- containment
- spatial
- alignment
- proximity
- repetition
- sequence
- contrast

Relation taxonomy は Reference Case 後に再検討する。

## Hierarchies

単一 importance にしない。

```yaml
hierarchies:
  semantic_priority:
    - headline
    - product-photo
    - offer-group
    - detail-group

  reading_order:
    - headline
    - offer-group
    - detail-group

  visual_prominence:
    headline: high
    product-photo: high
    offer-group: medium-high
    legal-note: low
```

順序リストと scalar 表現を混在させている点も検証対象。

## Constraints

```yaml
constraints:
  - id: preserve-product-image
    type: lock
    target: product-photo
    property: content

  - id: headline-copy-fixed
    type: hard
    target: headline
    property: content

  - id: legal-note-readable
    type: hard
    target: legal-note
    predicate: minimum-legibility

  - id: desired-open-space
    type: soft
    target: composition
    predicate: low-density
```

暫定区分:

- lock / immutable
- hard
- soft

## Art Direction

```yaml
direction:
  statements:
    - "落ち着いているが堅すぎない"
    - "商品を主役にする"
  references: []
  avoid: []
```

Art Direction を render token へ直接変換しない。

## Realization

resolved design decisions を保持する領域。

```yaml
realization:
  typography:
    headline:
      family: null
      weight: null
      size: null
      line_height: null
      tracking: null

  composition:
    headline:
      x: null
      y: null
      width: null
      height: null

  color: {}
  visual_treatment: {}
```

この層が Core か Medium Projection かは未確定。

## Dependency

最初の working draft では relation と別に dependency を明示する案を採用する。

```yaml
dependencies:
  - source: headline.content
    affects:
      - headline.typography
      - headline.geometry
      - composition.local
```

変更 propagation の実験後に relation graph へ統合できるか検討する。

## Evaluation

```yaml
evaluation:
  - criterion: visual-hierarchy
    target: document
    judgment: pass
    confidence: 0.8
    evidence: "headline and primary visual dominate before details"
    suggested_operations: []
```

初期 criteria:

- brief-fidelity
- content-correctness
- semantic-clarity
- grouping-coherence
- reading-order
- visual-hierarchy
- typography
- composition
- color
- medium-fitness
- constraint-satisfaction
- consistency

## Revision

```yaml
revisions:
  - id: rev-002
    instruction: "商品をもっと主役に。ただしコピーと写真は変更しない"
    preserve:
      - headline.content
      - product-photo.content
    targets:
      - product-photo.visual-prominence
    changed: []
    reevaluated: []
```

## Validation Questions for A4 Reference Case

Reference Case では次を確認する。

1. object と group の区別は自然か
2. semantic association と perceptual grouping を分ける価値があるか
3. hierarchy 3分割で不足しないか
4. Struct を relation pattern として再導入する必要があるか
5. Field 相当の概念が group / region / composition のどこに必要か
6. typography をこの粒度で扱えるか
7. geometry が schema を支配しすぎないか
8. dependency を明示しないと局所編集できないか
9. direction を model 内に保持する価値があるか
10. evaluation が修正操作へ接続できるか

この問いへの回答を経てから schema v0.1 を仕様候補へ昇格する。
