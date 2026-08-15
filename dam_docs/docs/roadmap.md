# DAM Roadmap Draft

## 方針

DAM は、仕様書だけで完成するモデルではありません。

実例ライブラリ、AI仕様、解析器、Linter、Refactor、Compiler を段階的に育てます。

## Phase 0: Design History

目的です。

- DAM がなぜ生まれたかを残す
- Struct / Field / Stack の判断経緯を残す
- 棄却した案を残す
- 仕様書の根拠を残す

成果物です。

- docs/history.md
- docs/decisions.md

## Phase 1: Core Specification

目的です。

- DAM の基本語彙を定義する
- Section / Field / Struct / Prime / Affix / Stack / Ornament を整理する
- HTML / CSS との関係を明確にする

成果物です。

- docs/specification.md
- docs/vocabulary.md
- docs/classing.md

## Phase 2: Pattern Library

目的です。

- Struct の実例を大量に蓄積する
- Stack の反復構造を分類する
- Field の代表パターンを整理する
- 人間とAIの共通教材にする

成果物です。

- patterns/struct/
- patterns/stack/
- patterns/field/
- patterns/ornament/
- patterns/anti-patterns/

優先度は最も高いです。

仕様だけでは DAM は伝わりません。実例の蓄積が DAM の品質を決めます。

## Phase 3: Human Guide

対象です。

- コーディング2年目前後の実装者
- HTML/CSS class設計に迷う人
- デザインカンプから構造を読みたい人
- AIに実装指示を出す人

目的です。

- デザイン上の二項構造を見つける
- Struct と Stack を区別する
- Field を使って視覚領域を把握する
- CSS class を見た目からではなく構造から決める

成果物です。

- guide/01-struct.md
- guide/02-stack.md
- guide/03-field.md
- guide/04-html-mapping.md
- guide/05-css-api.md

## Phase 4: AI Mapping Specification

目的です。

AI がデザインカンプや既存 HTML から DAM 構造を推論できるようにします。

入力です。

- design image
- HTML
- Figma-like layer tree
- screenshot
- wireframe

出力です。

- DAM relation model
- HTML mapping
- classing proposal
- CSS API mapping

推論対象です。

- Section
- Field
- Struct
- Prime
- Affix
- Stack
- Ornament

出力例です。

```yaml
fields:
  - id: hero
    section: top
    structs:
      - id: hero-title
        prime: h1
        affix: p.lead
      - id: hero-cta
        prime: div.copy
        affix: a.button
    ornaments:
      - selector: .hero-bg
        semantic: false
```

## Phase 5: DAM Analyzer

目的です。

既存 HTML を DAM として解析します。

検出します。

- Struct 候補
- Prime / Affix 候補
- Stack 候補
- Field 候補
- Ornament 候補
- class 命名の混在
- CSS Library の露出

解析例です。

```html
<figure>
  <img src="" alt="">
  This is caption.
</figure>
```

推論です。

- `figure` は Struct 候補
- `img` は Prime 候補
- text node は Affix 候補
- `figcaption` がない

## Phase 6: DAM Linter

目的です。

DAM の構造として不自然な HTML / class / CSS を検出します。

検出例です。

- Struct なのに Prime / Affix が不明
- caption 相当テキストが `figcaption` になっていない
- Ornament に `aria-hidden` がない
- 見た目 class が HTML に露出している
- Tailwind 等の utility class が上層HTMLに漏れている
- `content` wrapper が過剰
- Stack なのに反復構造が不明
- Section と Field の責務が混ざっている

出力形式です。

```yaml
level: warning
rule: figure-affix-without-figcaption
message: figure 内のテキストは Affix と推論できます。figcaption への変換を検討してください。
```

## Phase 7: DAM Refactor

目的です。

Analyzer / Linter の結果をもとに、HTML / class / CSS を機械的に改善します。

変換例です。

```html
<figure class="struct">
  <img class="prime" src="" alt="">
  This is caption.
</figure>
```

変換後です。

```html
<figure class="struct">
  <img class="prime" src="" alt="">
  <figcaption class="affix">This is caption.</figcaption>
</figure>
```

対象です。

- class の付与
- wrapper の削減
- `figcaption` の補完
- `aria-hidden` の付与
- 見た目 class の Site Base CSS への移動
- Tailwind utility の隠蔽
- Struct / Stack の関係宣言化

## Phase 8: DAM Compiler

目的です。

DAM Relation Model から HTML / CSS を生成します。

入力例です。

```yaml
struct:
  name: title-description
  prime: title
  affix: description
```

出力例です。

```html
<div class="struct title-description">
  <h2 class="prime">Title</h2>
  <p class="affix">Description</p>
</div>
```

将来的な出力先です。

- HTML
- CSS
- SCSS
- Figma annotations
- SwiftUI
- Flutter
- PDF / print layout

## Phase 9: Test Corpus

目的です。

Pattern Library をテストデータとして利用します。

用途です。

- AI推論のFew-shot
- Analyzer の検証
- Linter rule の検証
- Refactor のbefore/after検証
- Compiler のsnapshot test

成果物です。

- corpus/struct/
- corpus/stack/
- corpus/field/
- corpus/html-before/
- corpus/html-after/

## Phase 10: Tooling

想定ツールです。

- CLI
- VSCode extension
- Stylelint plugin
- HTML linter
- Figma plugin
- Browser extension
- AI prompt pack

CLI例です。

```bash
dam analyze index.html
dam lint index.html
dam refactor index.html --write
dam compile dam.yaml
```

## 優先順位

最初に作るべきものです。

1. Pattern Library
2. Core Specification
3. Classing / CSS API
4. AI Mapping Specification
5. Analyzer
6. Linter
7. Refactor
8. Compiler

Pattern Library を先に厚くする理由です。

DAM は抽象概念ですが、理解は実例から生まれます。実例が多いほど、人間にもAIにも伝わりやすくなります。
