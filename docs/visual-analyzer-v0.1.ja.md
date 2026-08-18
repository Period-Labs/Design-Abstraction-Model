# Visual Analyzer v0.1

Status: Provisional / Experimental  
Date: 2026-08-15

## Purpose

Visual Specialistが作成したAsset Briefと、Composition Strategyによって決まった画像領域に対し、実画像のpixel evidenceを取得する。

Visual Analyzerは「良い写真」を判定するものではない。

現在の責務は、pixelから直接観測できる値をDerived Visual Evidenceとして返し、Visual Criticが `unknown` を減らすことである。

## Pipeline

```text
Asset Brief
    ↓
Asset Provider / User Asset
    ↓
Bound Asset
    ↓
Composition Projection
    ↓
Image Analysis Request
  - target aspect ratio
  - overlay text regions
    ↓
Visual Analyzer
    ↓
Pixel Evidence
    ↓
Visual Critic
```

## v0.1 Measurements

- global mean luminance
- luminance standard deviation
- edge energy
- overlay-region luminance / variation / edge energy
- black/white text contrast proxy
- grid-based negative-space proxy
- target aspect ratioに対するcrop pressure

## Derived Geometry

Overlay領域は固定の「画像左上20%」等ではなく、Composition Projection後のDAM geometryから導出する。

例:

```text
Poster Overlay
hero geometry
headline geometry
      ↓
headline ∩ hero
      ↓
normalized image-space region
      ↓
pixel analysis
```

したがって同じ画像でもComposition Strategyが変われば評価対象領域も変わる。

## What Can Become Known

Pixel evidenceが取得できれば、以下の一部を `requires-asset-evaluation` から観測値へ移行できる。

- crop-suitability
- overlay-legibility proxy
- overlay-region complexity / negative-space proxy

## What Remains Unknown

v0.1では以下をpixel statisticsから推測しない。

- 被写体が何であるか
- 被写体が文字で隠れるか
- Briefと写真内容の意味的一致
- 視線・表情・商品の向き等のsemantic composition
- 写真の美的品質

特に `subject-occlusion` はsemantic evidenceが必要なためunknownのままとする。

## Threshold Policy

現在使用するcontrast / complexity / crop閾値は**実験用diagnostic threshold**であり、普遍的デザイン規則ではない。

これらは次のEvidenceで校正する。

- 研究知見
- 媒体別の可読性条件
- Human Preference / Human Validation
- 実案件におけるPattern outcome

閾値をDesign Knowledgeとして採用する場合は、適用媒体・条件・根拠・confidenceを記録する。

## Dependency

Visual AnalyzerはOptional DependencyとしてPillowを使用する。

```bash
python -m pip install -r requirements-visual.txt
```

通常のDAM生成はVisual Analyzer無しでも動作し、pixel evidenceが無い場合はVisual Criticが該当項目をunknownとして保持する。

## CLI

単体解析:

```bash
python scripts/dam.py analyze-visual path/to/image.jpg \
  --target-aspect-ratio 1.0 \
  --overlay-region headline,0.1,0.1,0.6,0.2
```

生成中に解析:

```bash
python scripts/dam.py generate brief.json \
  --analyze-assets \
  --asset-root . \
  --output output/example
```

## Next

Pixel Analyzerの次はSemantic Visual Analyzerである。ただし単一の巨大Visual Scoreにはせず、subject / saliency / faces / objects / text-safe-region等をEvidence Providerとして追加する。
