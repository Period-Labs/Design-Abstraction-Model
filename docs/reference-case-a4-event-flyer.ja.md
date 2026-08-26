# DAM Reference Case 01 — A4 Event Flyer

Status: Experiment / Provisional  
Date: 2026-08-15

## Purpose

DAM v0.1 Working Schema だけで、紙一枚物の設計状態をどこまで説明できるか検証する。

評価対象は成果物の美しさではなく、次である。

- design intent を保持できるか
- content と visual realization を分離できるか
- relation / group / hierarchy を表現できるか
- constraint / preserve を表現できるか
- 局所修正の影響範囲を追跡できるか
- Critic の指摘を design operation へ接続できるか

## Fictional Brief

架空の飲食店イベント告知チラシを使う。

### Format

- A4 portrait
- 店頭配布・掲示
- 主対象: 既存客および近隣住民

### Communication Goal

8月末に開催する炭火焼イベントを認知させ、予約を促す。

### Required Content

- 店名: 炭火食堂 山ノ辺
- event title: 夏の炭火祭
- date: 8月29日・30日
- offer: 対象メニュー20%OFF
- CTA: ご予約はこちら
- phone / QR
- access
- 注記

### Assets

- store logo
- grilled-food hero photograph
- QR code

### Direction

- 料理写真を主役にする
- 夏祭り感は出すが、縁日風の過剰な装飾にはしない
- 大衆的だが安売りチラシにはしない
- 情報量はあるが、第一印象でイベント名・料理・日付が把握できる

## Working DAM Representation

### Context

```yaml
context:
  medium: print
  format: A4
  orientation: portrait
  audience:
    - existing-customers
    - local-residents
  environment:
    - handout
    - in-store-poster
```

### Intent

```yaml
intent:
  communication_goal: event-awareness-and-reservation
  desired_action: reservation
  priorities:
    - event-recognition
    - food-appeal
    - date-recognition
    - offer-recognition
    - reservation
```

ここで `intent.priorities` と後述する semantic / visual hierarchy は同一ではない。

### Objects

```yaml
objects:
  - id: logo
    kind: image
    semantic_role: brand-identifier

  - id: event-title
    kind: text
    semantic_role: headline
    content: 夏の炭火祭

  - id: hero-photo
    kind: image
    semantic_role: primary-visual

  - id: event-date
    kind: text
    semantic_role: event-date
    content: 8月29日・30日

  - id: offer-value
    kind: text
    semantic_role: promotion-value
    content: 20%OFF

  - id: offer-target
    kind: text
    semantic_role: promotion-condition
    content: 対象メニュー

  - id: description
    kind: text
    semantic_role: body-copy

  - id: cta-label
    kind: text
    semantic_role: call-to-action
    content: ご予約はこちら

  - id: qr
    kind: image
    semantic_role: action-target

  - id: phone
    kind: text
    semantic_role: contact

  - id: access
    kind: text
    semantic_role: access-information

  - id: legal-note
    kind: text
    semantic_role: note
```

### Groups

```yaml
groups:
  - id: promotion
    members:
      - offer-value
      - offer-target
    semantic_role: promotion

  - id: reservation
    members:
      - cta-label
      - qr
      - phone
    semantic_role: conversion

  - id: venue-info
    members:
      - access
      - legal-note
    semantic_role: supporting-information
```

### Relations

```yaml
relations:
  - type: semantic-association
    from: event-title
    to: event-date

  - type: semantic-association
    from: event-title
    to: hero-photo

  - type: semantic-association
    from: promotion
    to: hero-photo

  - type: perceptual-grouping
    from: offer-value
    to: offer-target

  - type: perceptual-grouping
    from: cta-label
    to: qr

  - type: sequence
    from: event-title
    to: event-date
    predicate: before

  - type: sequence
    from: event-date
    to: promotion
    predicate: before
```

### Hierarchies

```yaml
hierarchies:
  semantic_priority:
    - event-title
    - event-date
    - hero-photo
    - promotion
    - reservation
    - description
    - venue-info
    - logo

  reading_order:
    - event-title
    - event-date
    - promotion
    - description
    - reservation
    - venue-info

  visual_prominence:
    hero-photo: very-high
    event-title: very-high
    event-date: high
    promotion: high
    reservation: medium-high
    description: medium
    logo: medium-low
    venue-info: low
```

### Constraints

```yaml
constraints:
  - id: hero-content-lock
    type: lock
    target: hero-photo
    property: content

  - id: logo-content-lock
    type: lock
    target: logo
    property: content

  - id: qr-content-lock
    type: lock
    target: qr
    property: content

  - id: event-date-copy
    type: hard
    target: event-date
    property: content

  - id: legal-legibility
    type: hard
    target: legal-note
    predicate: printable-legibility

  - id: first-glance
    type: soft
    targets:
      - event-title
      - hero-photo
      - event-date
    predicate: first-glance-recognition

  - id: avoid-bargain-flyer
    type: soft
    target: document
    predicate: avoid-excessive-promotional-density
```

### Direction

```yaml
direction:
  statements:
    - 料理写真を主役にする
    - 夏祭り感は出す
    - 縁日風の過剰装飾にはしない
    - 大衆的だが安売りチラシにはしない
  avoid:
    - excessive-decoration
    - excessive-promotional-badges
    - crowded-copy
```

## Initial Realization Hypothesis

実際の数値は renderer spike まで固定しない。

```yaml
realization:
  composition:
    primary_flow: top-to-bottom
    hero_photo:
      region: upper-middle
      scale: dominant
    event_title:
      region: upper
    promotion:
      region: overlapping-or-adjacent-to-hero
    reservation:
      region: lower-middle
    venue_info:
      region: footer

  typography:
    event_title:
      role: display
      prominence: very-high
    event_date:
      role: display-secondary
    offer_value:
      role: numeric-emphasis
    description:
      role: body
    legal_note:
      role: annotation
```

## Critique Pass 01

仮の初期構成に対する Critic をシミュレートする。

### Brief fidelity

Pass candidate. 主役・イベント認知・予約の意図はモデルに保持されている。

### Semantic clarity

Pass candidate. object role と group により内容構造は追跡できる。

### Grouping coherence

Issue candidate: `event-date` は event-title と semantic association がある一方、promotion と視覚的に近接させる場合、どちらの group に知覚されるべきかが Working Schema だけでは明示できない。

### Visual hierarchy

Issue candidate: hero-photo と event-title の両方が `very-high` であり、競合を許容するのか協調させるのかを表現する vocabulary がない。

### Typography

Insufficient. `role` と `prominence` だけでは line measure、wrap、font compatibility、numeric emphasis 等の interaction を検証できない。

### Art direction

Insufficient but expected. 「大衆的だが安売りではない」を下位 decision に投影する規則は schema 内には持たせていない。これは reasoning layer の責務候補。

## Revision Experiment 01

Instruction:

> 商品をもっと主役に。ただしコピーと写真そのものは変更しない。

### Preserve

```yaml
preserve:
  - all-text.content
  - hero-photo.content
  - logo.content
  - qr.content
```

### Target

```yaml
target:
  hero-photo.visual-prominence: increase
```

### Candidate Operations

- hero-photo geometry increase
- competing promotional decoration decrease
- title-photo overlap / adjacency reconsideration
- surrounding whitespace redistribution
- promotion visual prominence decrease if required

### Must Not Do

- replace hero photo
- rewrite copy
- delete offer
- hide reservation path

### Propagation observation

`hero-photo.visual-prominence ↑` は hero-photo 自身の property だけでは成立しない。相対的な visual prominence なので、他 object の scale / contrast / spacing にも影響する。

したがって `visual-prominence` は単純 object scalar ではなく、他要素との comparative relation または evaluation-derived property である可能性がある。

これは Working Schema の重要な修正候補。

## Findings from Reference Case

### F1. Relation と Group は両方必要そう

semantic association と perceptual grouping は同一ではない。event-date は event-title と意味的に関連しても、視覚上は promotion とまとまる可能性がある。

### F2. Hierarchy は「値」だけでは不足

visual prominence は相対的であり、競合・協調関係を持つ。単一 object の `high/low` だけでは設計意図を十分説明できない。

### F3. Struct は限定パターンとして再登場し得る

`offer-value + offer-target`、`cta-label + qr` は旧 Struct 的に見える。しかしこれらは同じ種類の二項関係ではない。

- offer-value / offer-target: semantic completion + perceptual group
- cta-label / qr: instruction + action target

よって Prime/Affix の一種類へまとめるより、Relation pattern として subtype 化する方が自然に見える。

### F4. Field 相当の概念はまだ必要かもしれない

`upper hero area`、`footer information area` のような perceptual / compositional region を objects/groups だけで記述すると不便。

ただし旧 Field をそのまま採用するのではなく、`Region` / `Composition Region` として再検討する価値がある。

### F5. Art Direction は model property より reasoning input に近い

Direction を DAM に保持する価値はあるが、resolved visual property と同列には置かない方がよい。

### F6. Evaluation-derived properties が存在する

visual prominence、balance、density、grouping coherence 等は object の直接 property というより、rendered result に対する評価から得られる性質を含む。

DAM は authored state と evaluated state を区別する必要がある可能性が高い。

## Proposed Model Adjustment

次の概念追加を Core Candidate へ上げる。

- Region
- Comparative / relative relation
- Evaluated Property
- Authored vs Derived State
- Relation Pattern

次の概念を修正候補とする。

- `visual_prominence` を単純 scalar から相対・評価可能な概念へ
- `direction` を realization とは別の reasoning context として保持
- Struct を universal primitive ではなく relation pattern として扱う

## Next Experiment

同じ brief に対して、次は Working DAM から具体 geometry / typography を持つ SVG layout を手動または簡易 renderer で生成する。

その段階で確認する:

- Region が実際に必要か
- text wrapping による dependency
- visual prominence の評価方法
- hard/soft constraints の衝突
- local revision で何が再計算されるか
