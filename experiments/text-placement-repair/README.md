# Experiment: Evidence-guided Text Placement Repair

## Hypothesis

Poster Overlayで重要被写体とHeadlineが衝突した場合、Pixel/Semantic Evidenceから得たText Placement Candidateを実際のDAM geometryへ適用し、再評価でplacement-specific riskが減少した場合だけ採用できる。

## Scope

この実験ではSemantic Evidence fixtureを使用する。Vision detector自体の品質は検証対象外。

検証すること:

- baseline headlineがface領域と衝突する
- safe candidateへheadlineを移動するとsubject-occlusion riskが減る
- copy / typography / hero assetは保持される
- riskが改善しない場合はgeometryを変更しない

## Run

```bash
PYTHONPATH=src pytest -q tests/test_placement_repair.py
```

生成pipelineでは `--semantic-evidence` と、必要に応じて `--analyze-assets` を併用する。実画像がある場合、各placement trialは位置変更後のoverlay regionでpixel evidenceも再取得する。

## Finding

Text Placement Candidateは提案値のまま採用しない。候補をDAMへProjectionした後、Visual Criticで再評価し、baselineよりplacement-specific riskが下がる場合のみApplied Stateへ昇格させる。

したがって現在のloopは以下になる。

```text
Visual Pattern
  -> Initial Placement
  -> Pixel / Semantic Evidence
  -> Text Placement Candidates
  -> Trial Projection
  -> Re-analyze
  -> Re-critique
  -> adopt only measured improvement
```

## Limitation

- v0.1はHeadlineのpositionだけを変更し、font/size/footprintは変更しない
- coarse 4x4 placement gridを使用する
- crop transformはまだ近似
- placement risk utilityは局所比較専用で、美的品質スコアではない
