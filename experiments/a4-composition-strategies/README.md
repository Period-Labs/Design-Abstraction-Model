# A4 Composition Strategy Experiment

Status: Experimental

## Purpose

`primary visualを主役にする` という同じintentに対し、単なるscale/gap等の微調整ではなく、Composition Strategyそのものが異なる案を比較する。

## Strategies

- `hero-dominant`: 大きなPrimary Visualを中心に、headline/dateを上部、説明群を下部へ整理
- `editorial`: headline/dateを情報Groupとしてまとめ、Primary Visualを独立Regionとして扱う
- `poster-overlay`: Primary Visualを大きな背景Regionとし、headline/dateをoverlayする

## Hypothesis

人間が明確に差を認知できる候補を作るには、parameter-level operationだけでなく、複数Relation/Region/Hierarchyを一括変更するComposition Strategy / Transformation Patternが必要である。

旧DAMのStruct / Pattern Libraryは、この上位操作を記述する候補として再評価する。

## Files

- `fixture.json`: 共通入力DAM
- `run.py`: Strategyを適用しSVGを再生成する実験スクリプト
- `index.html`: 3案比較
- `outputs/*.svg`: 生成済みReference Artifact

## Evaluation

この実験では、どれが「最良」かを自動確定しない。まず人間が明確に差を認知できることを成立条件とする。その後、Brief/Intent fidelity、hierarchy、grouping、readability等をCriticへ追加する。
