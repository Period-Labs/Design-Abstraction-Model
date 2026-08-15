# Design Abstraction Model v0.1 — Provisional Specification

Status: Provisional  
Date: 2026-08-15

## 1. Purpose

Design Abstraction Model（DAM）は、デザインの目的・意味・関係・表現・制約・変更状態を、特定の成果物形式から分離して保持するための中間表現である。

DAM は完成画像、HTML、SVG、PDF 等そのものではない。それらを生成・解析・編集する際に、人間・AI・Validator・Critic・Renderer が共有する design state を表現する。

本仕様は v0.1 の provisional specification であり、研究と Reference Implementation により変更される。

## 2. Evidence Policy

DAM の概念定義は次の優先順位で更新する。

1. 一次研究、標準、再現可能な研究知見
2. 確立した専門実務
3. Corpus / Reference Implementation の検証結果
4. 個人の経験・直感・設計仮説

実務上の観察は hypothesis として保持するが、研究知見と矛盾した場合は DAM 側を再検証する。

## 3. Core Separation

DAM は少なくとも次を分離する。

### 3.1 Intent / Context

デザインが何を達成すべきか、誰に対して、どの媒体・利用条件で成立すべきかを表す。

### 3.2 Content / Asset

コピー、画像、ロゴ、データ、必須表示情報等の入力資源を表す。

### 3.3 Object

アドレス可能なデザイン対象。text、image、shape 等の実体を持ち得る。

Object は semantic role と同一ではない。

### 3.4 Semantic Role

Object がデザイン内で担う意味・機能。headline、caption、CTA、evidence、primary visual 等。

### 3.5 Relation

Object / Group 間の関係を第一級概念として扱う。

Relation の taxonomy は未確定だが、少なくとも以下を分離候補とする。

- semantic association
- perceptual grouping
- alignment / spatial relation
- reading sequence
- repetition
- contrast / comparison

旧 DAM の Struct は Relation の上に成立する named relation pattern 候補として保持する。

### 3.6 Group / Region

複数 Object を意味的・知覚的・構造的にまとめる単位。

semantic group と perceptual group は一致するとは限らない。

旧 Field は perceptual / visual region 候補として再定義を検討する。

### 3.7 Hierarchy

Hierarchy を単一の importance 値として扱わない。

少なくとも以下を分離する。

- semantic importance
- reading order
- visual prominence

意味的に重要でも視覚的には弱く表現する情報が存在するためである。

## 4. Authored State and Derived State

DAM は authored state と derived / evaluated state を分ける。

### Authored State

人間・AI・ルールが明示的に決定する値。

例:

- content
- asset reference
- semantic role
- geometry intent
- font size
- relation
- constraint
- art direction

### Derived State

rendering / measurement / evaluation によって導出される値。

例:

- line count
- rendered text height
- collision
- actual visual prominence
- grouping strength
- constraint satisfaction

Derived State を authored property と同一視しない。

## 5. Art Direction

Art Direction は `style prompt` と同義ではない。

Art Direction は意図・文脈・文化的参照等を下位の design decisions へ投影する上位状態として扱う。

`上品` → `余白を一定量増やす` のような固定変換ルールは原則として採用しない。

想定フロー:

```text
Art Direction
    ↓
Context-aware interpretation
    ↓
Design operation candidates
    ↓
Constraint solving
    ↓
Render
    ↓
Critique
```

## 6. Constraint Model

Constraint は局所編集・媒体適応・production requirement の基礎とする。

最低限保持する候補:

- type
- target object / property / relation
- hard / soft
- origin
- priority
- rationale

### 6.1 Hard Constraint

違反してはいけない条件。

例:

- canvas boundary
- legal required content
- locked asset
- production requirement

### 6.2 Soft Constraint / Preference

可能な限り満たすが、hard constraint と衝突した場合は調整可能な要求。

例:

- もっと目立たせたい
- 余白を増やしたい
- 特定の配置傾向を保ちたい

### 6.3 Property-level Preserve

Object 全体ではなく property 単位で preserve できる。

例:

- image asset は固定
- image geometry は変更可
- copy content は固定
- typography は変更可

## 7. Revision Model

DAM の変更は、最終 state だけでなく revision record を持てるものとする。

最低限:

- operation
- request
- applied
- constraint adjustments
- DAM diff
- preserve assertions
- validation result

重要な区別:

```text
Requested State != Applied State
```

例として「4倍目立たせる」という要求が hard canvas constraint により 1.1倍へ調整される場合、その差を provenance として保持する。

## 8. Dependency and Reflow

Design change は対象 Object のみで完結しない場合がある。

Reference Implementation では、copy length の変更から以下の依存を確認した。

```text
Content
  ↓
Typography metrics
  ↓
Object geometry
  ↓
Neighbor relations / reading sequence
  ↓
Composition reflow
```

Dependency の表現形式は未確定だが、local revision の中核要件とする。

## 9. Validator and Critic

Validator と Critic を分離する。

### Validator

比較的決定的な条件を検証する。

例:

- canvas内に収まるか
- locked property が変更されていないか
- required content が存在するか
- production constraint を満たすか

### Critic

デザイン上の評価を複数軸で行う。

候補:

- brief fidelity / intent fit
- semantic clarity
- hierarchy
- typography
- layout / spatial coherence
- color harmony
- visual coherence
- legibility / readability
- medium fit

Critic は単一 aesthetic score を正解として返さない。

## 10. Renderer / Projection

DAM と成果物形式を分離する。

初期:

```text
DAM → SVG
```

将来:

```text
DAM
├─ Print projection → SVG / PDF / DTP format
├─ Web projection → semantic HTML / CSS / assets
├─ UI projection → implementation-specific representation
└─ Temporal projection → video / motion representation
```

Core + Medium Extensions が妥当かは引き続き検証する。

## 11. Existing DAM Vocabulary Mapping

| Existing term | v0.1 provisional interpretation |
| --- | --- |
| Section | semantic / structural region candidate |
| Field | perceptual / visual region candidate |
| Struct | named relation pattern candidate |
| Prime | reference role inside a relation pattern; unresolved |
| Affix | attached role inside a relation pattern; unresolved |
| Stack | repeated group / repeated operation candidate |
| Ornament | non-primary informational visual; rhetorical semantics unresolved |

既存語彙は削除しないが、Core primitive として固定しない。

## 12. Reference Implementation Boundary

v0.1 の最初の実証対象は A4 一枚物とする。

現在実装済み:

- JSON design state
- text / image objects
- semantic role
- geometry / typography
- relations
- hard property preserve
- copy revision + reflow
- visual prominence operation
- hard canvas constraint resolution
- revision provenance
- DAM diff
- minimal multi-axis diagnostic
- SVG renderer

## 13. Not Yet Specified

- complete Relation taxonomy
- complete Group / Region taxonomy
- real typography measurement
- semantic hierarchy scoring
- actual visual prominence measurement
- color model
- Art Direction reasoning
- multi-agent boundaries
- soft constraint solver
- relation-aware layout solver
- schema validation format
- medium extension schema
- Critic implementation

これらは Backlog / Research の対象とし、v0.1 provisional core を不要に膨張させない。
