# Experiment: Composition Strategy Level

Status: Experimental  
Date: 2026-08-15

## Trigger

A4 primary visual searchでscale / prominence / gap等を変えた複数案を生成したが、人間が見て違いを認知しづらかった。

## Hypothesis

Design candidateの探索単位がparameter-level operationのみでは、意味のある代替案を形成できない場合がある。

より上位に、複数Region / Relation / Hierarchy / Typography decisionをまとめて変更する `Composition Strategy` または `Transformation Pattern` が必要である。

## Reference Strategies

`experiments/a4-composition-strategies/` に次の3案を実装した。

1. Hero dominant
   - Primary Visualを大面積Regionとして支配的にする
   - headline/dateを上部へまとめる
   - description/venueを下部へ分離する

2. Editorial
   - headline/dateを一つの情報Regionとしてまとめる
   - Primary Visualを独立Region化する
   - 本文とvenueを編集的な間隔・区切りで処理する

3. Poster overlay
   - Primary Visualを背景Regionとして拡張する
   - headline/dateをvisual上にoverlayする
   - 二次情報を暗いfooter Regionへまとめる

## DAM Feedback

Composition Strategyは単なるgeometry presetではない。

少なくとも以下の差分を一つのまとまりとして扱う候補である。

- Region structure
- group structure
- relation set
- hierarchy realization
- overlay / containment
- typography role
- whitespace strategy
- background / foreground relation

旧DAMの `Struct` / `Pattern Library` は、このような上位の再利用可能な関係パターンを表す概念として再評価する価値がある。ただし旧定義をそのまま採用しない。

## Next

次は3案について、人間が認知する差とCriticが測定する差を比較する。

Critic候補軸:

- intent / brief fidelity
- visual hierarchy
- primary visual dominance
- semantic grouping
- reading order
- legibility
- information preservation
- constraint satisfaction

これにより `parameter operation → strategy pattern → render → derived state → critique` の階層を検証する。
