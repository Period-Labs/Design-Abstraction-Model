# First Generator CLI

Creative Brief から Pattern retrieval、projection、critic、repair、SVG rendering を1コマンドで通す縦断実験です。

## Run

```bash
python scripts/dam.py generate experiments/first-generator-cli/brief.json \
  --fixture examples/a4-event-flyer/base.json \
  --patterns knowledge/patterns \
  --output experiments/first-generator-cli/outputs
```

## Expected

- candidate SVG を生成する
- `outputs/result.json` に retrieval / projection / critique / repair / unresolved項目を記録する
- visual-first briefでは Poster / Visual Overlay が retrieval 上位候補になる
- 画像解析に必要な情報が不足する評価項目は unresolved として保持する

## Purpose

評価対象は完成デザインの品質ではなく、Briefから成果物候補と判断traceまで一貫して生成できることです。
