# Relation-aware Layout / Art Direction Experiment

Status: Experiment  
Date: 2026-08-15

## Purpose

DAM v0.1 の relation / constraint / art direction 仮説を、A4 Reference Engine 上でさらに検証する。

## Relation-aware Layout

新たに次の relation を最小実装した。

- `align-left`
- `vertical-gap`

これらは object の絶対座標そのものではなく、object 間で満たしたい関係を表す。

### Hard / Soft の分離

`vertical-gap` では以下を分離した。

- `min_gap`: hard minimum
- `gap`: preferred value

これにより「最低16pxは離す。ただし可能なら32px空けたい」のような条件を表現できる。

property-level `preserve-property` が geometry に設定されている場合、soft relation のために geometry を変更しない。

この結果、solver の優先順位として少なくとも次が必要になる。

```text
hard preserve / hard production constraints
                 ↓
hard relational constraints
                 ↓
soft relational preferences
                 ↓
aesthetic optimization
```

## Relation Validation

Relation は適用時の operation だけでなく、適用後に評価可能である必要がある。

現在は次を区別する。

- relation satisfied
- hard portion satisfied
- soft preference satisfied
- blocked by preserve

したがって Relation は renderer instruction ではなく、DAM state に保持される設計関係とする方向が妥当である。

## Art Direction

`上品`, `落ち着いた`, `親しみやすい` 等を固定パラメータへ直接変換しない。

実験では Art Direction instruction から、例えば次の candidate operation を返す。

- reduce-density
- review-typographic-contrast
- review-palette-complexity
- reduce-formality
- increase-warmth

各 candidate は confidence を持つ。

重要なのは、これらを universal mapping としないことである。

```text
Art Direction Instruction
          ↓
Contextual Interpretation
          ↓
Candidate Operations
          ↓
Constraint / Preserve Check
          ↓
Render / Derived State
          ↓
Critic
          ↓
Select / Reject / Revise
```

この閉ループを採用候補とする。

## Findings

### 1. Relation と Geometry は分離すべき

`date.x = 72` は実装状態であり、`date aligns-left-with headline` は設計関係である。

同じ座標でも relation の意味は異なるため、両者を同一視しない。

### 2. Soft Constraint は第一級概念が必要

すべての条件を満たす／違反の二値で扱うと、デザイン上の preference を記述できない。

hard constraint と soft preference を区別し、solver が trade-off を扱える必要がある。

### 3. Preserve は Solver より優先される

「この位置は変えない」が hard preserve であれば、alignment preference より優先される。

### 4. Art Direction は Operation Generator に近い

Art Direction は renderer property ではなく、複数の design operation を提案する上位条件として扱う方が自然である。

### 5. Critic が Art Direction の実体化に必要

Art Direction から candidate を出しただけでは、どれが文脈に適するか決まらない。

したがって Generator / Solver / Renderer / Critic の閉ループが必要になる。

## Next

次に検証する。

1. relation を複数同時に満たす小規模 solver
2. conflicting soft constraints の priority / weight
3. typography measurement spike
4. Art Direction candidate を実際の DAM revision へ適用
5. Critic による before/after 比較と candidate selection

Typography については、推定文字幅ではなく、実際のフォントメトリクスまたは browser/SVG measurement を使用した検証へ進む。
