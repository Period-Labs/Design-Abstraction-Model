# Visual Analyzer Reference Experiment

Status: Experimental  
Date: 2026-08-15

## Purpose

実画像をComposition Patternへbindingした後、pixel evidenceだけで判定できる範囲を確認する。

対象:

- overlay text regionのluminance / contrast
- local complexity / negative-space proxy
- target aspect ratioに対するcrop pressure

対象外:

- 被写体認識
- subject occlusion
- 写真内容とBriefの意味的一致
- 美的品質の総合評価

## Fixtures

`quiet-dark.pgm` は均一な暗部。白文字overlayに高いcontrastを返すことを期待する。

`busy-checker.pgm` は高周波checker pattern。quiet-darkよりnegative-space scoreが低くなることを期待する。

PGMを使う理由は、binary assetを増やさずrepo内でpixel fixtureを再現可能にするため。実運用ではPNG/JPEG等をPillowで読む。

## Run

```bash
python -m pip install -r requirements-visual.txt
python scripts/dam.py analyze-visual experiments/visual-analyzer/quiet-dark.pgm \
  --target-aspect-ratio 1 \
  --overlay-region headline,0.1,0.1,0.6,0.2 \
  --output /tmp/quiet-dark-analysis.json
```

## Interpretation

数値はDesign Quality Scoreではない。Visual Criticへ渡すpixel evidenceである。

特に `overlay-legibility` がpixel evidenceで解決しても、`subject-occlusion` はsemantic evidenceが無いためunknownのまま残す。
