# DAM v0.1 A4 Engine Experiment

Status: Experiment  
Date: 2026-08-15

## Purpose

DAM v0.1 Working Schema の候補を、A4 一枚物の最小 renderer / revision engine で反証する。

この実験の目的は完成度の高いグラフィックを生成することではなく、次の性質をプログラムとして成立させられるか確認することである。

- design state と renderer の分離
- copy 変更から typography / geometry / reflow への依存伝播
- visual prominence の局所変更
- asset / content の preserve
- revision 前後の DAM diff
- hard constraint validation

## Implementation

実験コード:

- `src/dam_experiment/engine.py`
- `examples/a4-event-flyer/base.json`
- `scripts/dam_exp.py`
- `tests/test_revision.py`

Python 標準ライブラリのみを使用する。

## Current Model Slice

この実験では DAM 全体を実装せず、A4 ケースに必要な最小部分だけを使う。

- canvas / medium
- intent
- art direction keywords
- objects
- semantic role
- geometry
- typography
- visual prominence
- semantic association
- reading sequence
- hard constraints

## Experiment 1: Copy Change and Reflow

変更:

- `夏のビール祭り`
- → `真夏のクラフトビールフェスティバル`

期待:

- headline content のみを直接変更する
- 文字量増加によって line count が増える
- headline geometry の高さが増える
- reading sequence を保つため date 以下を下方へ reflow する
- body copy 等の内容は変更しない
- canvas constraint を維持する

この実験により、Content → Typography Metrics → Geometry → Neighbor Layout という dependency chain の必要性を確認する。

## Experiment 2: Visual Prominence and Preserve

変更:

- primary visual の visual prominence を高める

現在の最小実装:

- hero geometry を拡大する
- hero prominence を上げる
- 競合する高 prominence object をわずかに下げる
- hero asset を preserve する
- copy / asset 自体は再生成しない

この実装は最終アルゴリズムではない。重要なのは「目立たせる」という要求を image regeneration と同一視せず、複数の design properties と周辺 relation の変更候補として扱えることを確認する点にある。

## Test Result

ローカル実験では次の3テストが通過した。

1. copy change causes reflow while preserving unrelated content
2. prominence change preserves the hero asset
3. the DAM state renders to SVG

## Findings

### 1. Reflow は単なる renderer detail ではない

Copy length が変わると、typography metrics と geometry を介して他 object の position に影響する。

したがって dependency は DAM の revision model に必要である。

### 2. Authored State と Derived State を分離した方がよい

`content`, `font_size`, `width` は authored state だが、`line_count`, rendered height, collision は derived state である。

最終 schema では両者を同じレベルの永続属性として扱わない方がよい可能性が高い。

### 3. Visual Prominence は scalar だけでは不十分

現実の prominence は size, contrast, position, whitespace, neighboring elements 等の関係によって生じる。

現在の `visual_prominence: 0.x` は意図または評価値としては使えるが、単一の描画プロパティとして扱うべきではない。

### 4. Preserve は property 単位で必要

Object 全体を lock するだけでなく、`asset` は固定しながら geometry は変更する、といった property-level preserve が必要である。

### 5. Constraint conflict policy が未実装

今後、prominence を上げた結果 canvas / minimum spacing / other locked geometry と衝突するケースが必要になる。

## Known Limitations

- text metrics は近似であり、実フォントメトリクスを使用していない
- SVG renderer は確認用で、production typography を目的としない
- visual prominence operation は heuristic
- semantic / perceptual group の solver は未実装
- hard / soft constraint conflict resolution は未実装
- art direction reasoning は未実装
- Critic / multi-axis evaluation は未実装

## Next Experiment

次に検証する。

1. property-level lock / preserve
2. hard constraint と soft preference の衝突
3. relation-aware layout operation
4. before / after の revision record と provenance
5. Critic の multi-axis evaluation
6. 実フォントメトリクスまたは browser/SVG measurement を用いた typography spike

これらを通した後、DAM v0.1 schema の serialization 形式を provisional specification として固定する。
