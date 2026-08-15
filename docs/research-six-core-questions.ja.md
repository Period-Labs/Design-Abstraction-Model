# DAM Six Core Research Questions

Status: Research / Provisional  
Date: 2026-08-15

## Purpose

DAM v0.1 schema に進む前に、モデルの未確定部分を6つの研究課題に絞って一巡した結果をまとめる。

本書は確定仕様ではない。一次研究・専門研究を中心に、現時点で設計判断へ使える範囲と、Reference Implementation でしか決められない範囲を分ける。

## Q1. 要素間の Relation は何種類あるか

### Findings

Graphic layout generation では、要素の絶対座標だけでなく、要素間の mutual relation を明示的に扱う研究が複数存在する。

Neural Design Network (ECCV 2020) は user-specified relations から complete relation graph を予測し、その graph から layout を生成する。Semantic Grouping Guidelines (2023) は、意味的に関連する UI 要素が適切に group されることを理解のために重要とし、設計ツールへ実装可能な grouping guidelines と computational metrics を提示している。

これらから、DAM の Relation は少なくとも単一種類ではなく、意味・知覚・空間・反復等を区別できる必要がある。

### Working taxonomy

現時点の候補:

- semantic association: 内容・意味上の関連
- perceptual grouping: 一つのまとまりとして知覚される関係
- containment: 領域・group への包含
- spatial relation: above / below / beside / overlap 等
- alignment: edge / center / baseline 等の整列
- proximity: 距離に基づく関係
- repetition / correspondence: 同型・反復・対応
- sequence / reading relation: 読み順・進行順
- contrast relation: 強弱・差異による関係

この taxonomy は暫定であり、Gestalt 原則をそのまま relation type と同一視しない。

### DAM consequence

既存 `Struct = Prime + Affix` は Relation の一般形ではない。retain する場合は、特定の semantic/perceptual relation pattern として位置づける。

`Stack` も relation primitive ではなく、repetition + grouping + spatial arrangement の複合 pattern である可能性が高い。

## Q2. Hierarchy をどうモデル化するか

### Findings

Hierarchy は単一の importance 値では表現しにくい。

少なくとも次を分離する必要がある。

- semantic importance: 情報・目的上の重要性
- reading / sequence priority: 読ませる順序
- visual prominence: 視覚的な目立ちやすさ

これらは一致する場合もあるが、必ずしも一致しない。

例えば法定注記は semantic requirement として重要でも、visual prominence は低く設計されることがある。逆に装飾的な大見出しが強い visual prominence を持っても、情報量として最重要とは限らない。

Slide Gestalt は visual/textual correspondence から slide deck の hierarchical grouping を抽出しており、視覚構造から階層を推定できる可能性を示す。Attribute-conditioned Layout GAN では reading-order が layout condition の一つとして独立して扱われる。

### DAM consequence

DAM v0.1 では `importance` 一項へ畳み込まず、少なくとも semantic priority / reading order / visual prominence を別属性または別 relation として表現できるようにする。

## Q3. Art Direction を具体的な Design Decision へどう落とすか

### Findings

この領域は layout / grouping / constraints より研究が分散している。

「上品」「親しみ」「先進的」等の高次 art direction を、普遍的な固定ルールとして `whitespace + 20%` や `saturation - 10%` に変換できる根拠は見つからない。

一方、視覚的印象が単一属性で決まらないことは示されている。Tuch et al. (2012) は website aesthetics の first impression に visual complexity と prototypicality が非常に短時間で影響することを実験的に示した。TASTE (2026) も professional designers が typography / visual hierarchy / color harmony / layout / brief fidelity 等の複数軸で評価することを示す。

### DAM consequence

Art Direction は直接的な render parameter ではなく、複数の design decision に影響する上位 intent / constraint / preference として扱う。

```text
Art Direction
  ↓
contextual interpretation
  ↓
Typography / Density / Space / Color / Image Treatment / Decoration / Composition
  ↓
multi-axis critique
```

高次指示から下位属性への projection は固定 lookup table ではなく、文脈・reference・medium・brand constraints と Critic の評価を介する推論とする。

## Q4. Typography を DAM がどこまで扱うか

### Findings

Typography は単なる visual property ではなく、content、semantic role、hierarchy、available space、layout と相互依存する。

Microsoft Designer を対象とした font-pair recommendation research (2025) では、design intent と font visual embeddings / stroke width / category / heading-subheading pairing を組み合わせて文脈依存の font recommendation を行っている。

TASTE は typography を独立評価軸として扱い、StructuredEdit は typography を constraint-aware editing の主要対象に含める。

Text 内容が変化すると line breaks、block geometry、周囲 layout が変化するため、Typography を renderer の末端属性だけにすると局所編集時の依存 propagation を扱えない。

### DAM consequence

DAM Core には少なくとも typography の semantic interface が必要。

候補:

- typographic role
- hierarchy relation
- family / category / style reference
- size / weight / line-height / tracking 等の resolved properties
- text measure / line wrapping constraints
- typography-to-layout dependency

具体的 font engine / font file は renderer / environment concern と分離する。

## Q5. 局所変更時にどこまで再計算するか

### Findings

Constraint-aware / controllable layout research は hard/soft constraints と partial layout preservation を支持する。

NDN は user-specified relations を constraint として layout を生成する。BLT は masked attributes を iterative refinement し controllable layout generation を行う。ORC Layout は hard/soft linear constraints と OR-constraints によって viewport が変化しても一つの layout specification から適応する。Image-aware Layout Generation (2026) は partial layout constraints を保持しながら残りを生成する。

StructuredEdit (2026) は graphic design editing を pixel regeneration ではなく parameter manipulation として扱い、hard design constraints を組み込むことで constraint satisfaction を改善する。

### DAM consequence

局所変更は「対象だけ変更」ではなく、次の三層を区別する。

1. immutable / locked: 変更禁止
2. hard constraint: 必ず満たす条件
3. soft dependency / preference: 必要に応じて再計算可能

変更 propagation は dependency graph に基づく。

例:

```text
headline prominence ↑
  ├─ typography size/weight candidate
  ├─ local spacing candidate
  ├─ contrast candidate
  └─ surrounding composition reflow candidate

locked: copy, primary image
```

再計算の範囲を普遍ルールだけで固定せず、constraint solver / agent reasoning / evaluation を組み合わせる。

## Q6. 何をもって「良くなった」とするか

### Findings

単一 aesthetic score は DAM の Critic には不十分。

TASTE (2026) は professional designers の preference を複数 criteria に分解し、単一 holistic preference だけでは重要な差異を潰すことを問題としている。また既存 VLM judges の professional designer majority との一致率にも限界を報告している。

Semantic Grouping Guidelines は expert evaluation と computational metrics が severe grouping issues の多くを共通して検出できることを示す。

したがって、一部の評価軸は自動 metric 化できるが、すべての aesthetic / intent judgment を一つの judge model へ委ねるべきではない。

### Initial evaluation axes

- brief fidelity / intent fit
- content correctness
- semantic clarity
- grouping coherence
- reading order
- visual hierarchy
- typography
- layout / composition
- color harmony / contrast
- medium fitness
- constraint satisfaction
- consistency

将来的に attention / visual complexity / prototypicality 等を補助 metric として扱う可能性がある。

### DAM consequence

Critique は multi-axis report とし、各軸に根拠・confidence・対象を持てる構造を検討する。

```text
evaluation:
  criterion
  target
  score_or_judgment
  evidence
  confidence
  suggested_operation
```

## Cross-question synthesis

現時点で最も強い DAM Core 仮説は次である。

```text
Intent / Context
      ↓
Content + Semantic Roles
      ↓
Relations / Groups / Hierarchies
      ↕
Constraints / Dependencies / Preserve
      ↓
Design Operations
      ↓
Visual Realization
  ├ Typography
  ├ Composition
  ├ Color
  └ Visual Treatment
      ↓
Medium Projection / Renderer
      ↓
Artifact
      ↓
Multi-axis Evaluation
      └────────────→ Revision
```

## What research can decide now

研究から比較的強く支持できる:

- Relation を第一級概念にする
- grouping と semantic structure を区別して扱う
- reading order と visual prominence を分離する
- hard/soft constraints と partial preservation を持つ
- editable structured representation を生成物の中心にする
- Critic を multi-axis にする
- Typography を layout と相互依存する概念として扱う

## What requires Reference Implementation

研究だけでは決めきれない:

- Relation taxonomy の最終粒度
- Struct / Field / Stack の retain/revise/supersede
- dependency propagation の実際の範囲
- Art Direction projection の実用的な表現
- Core と Static Extension の境界
- schema serialization の最適形
- Critic 各軸の threshold / weighting

次の検証は A4 Reference Case を DAM 候補構造で手動記述し、説明不能・過剰モデル化・変更 propagation の破綻を観察する。

## Primary / High-value Sources

- Google Research, Neural Design Network: Graphic Layout Generation with Constraints, ECCV 2020: https://research.google/pubs/neural-design-network-graphic-layout-generation-with-constraints/
- Google Research, Towards Semantically-Aware UI Design Tools, 2023: https://research.google/pubs/towards-semantically-aware-ui-design-tools-design-implementation-and-evaluation-of-semantic-grouping-guidelines/
- Google Research, Slide Gestalt, CHI 2023: https://research.google/pubs/slide-gestalt-automatic-structure-extraction-in-slide-decks-for-non-visual-access/
- Google Research, ORC Layout, CHI 2019: https://research.google/pubs/orc-layout-adaptive-gui-layout-with-or-constraints/
- Google Research, BLT: Bi-directional Layout Transformer, ECCV 2022: https://research.google/pubs/blt-bi-directional-layout-transformer-for-controllable-layout-generation/
- TASTE, 2026: https://arxiv.org/abs/2605.20731
- StructuredEdit, 2026: https://arxiv.org/abs/2607.04612
- CreatiPoster, 2025: https://arxiv.org/abs/2506.10890
- COLE, 2023: https://arxiv.org/abs/2311.16974
- AI Based Font Pair Suggestion Modelling for Graphic Design, 2025: https://arxiv.org/abs/2501.10969
- Attribute-conditioned Layout GAN, 2020: https://arxiv.org/abs/2009.05284
- Tuch et al., Visual complexity and prototypicality, 2012: https://research.google/pubs/the-role-of-visual-complexity-and-prototypicality-regarding-first-impression-of-websites-working-towards-understanding-aesthetic-judgments/
