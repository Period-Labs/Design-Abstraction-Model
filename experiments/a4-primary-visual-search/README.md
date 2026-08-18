# A4 Primary Visual Search

DAM v0.1 の bounded multi-operation search を目視検証する Reference Experiment。

## Question

「primary visual をもっと主役にする」という design intent は、単純な画像拡大より複数 operation の組合せで改善するか。

## Variants

- A: hero scale increase
- B: secondary information de-emphasis
- C: whitespace increase
- A+B / A+C / B+C / A+B+C
- baseline

## Evaluation

この段階では自動 Critic の選択を正解とみなさない。`index.html` で全候補を比較し、人間評価との差を Critic / Derived Visual State の不足として記録する。

## Reproducibility

`fixture.json` が入力状態、`outputs/` が生成結果。`run.py` は repository の DAM engine を使って全候補を再生成する。