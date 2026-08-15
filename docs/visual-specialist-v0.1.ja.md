# Visual Specialist v0.1

Status: Experimental  
Date: 2026-08-15

## Purpose

Visual Specialist は、primary visual が未指定または要件不明な場合に、画像そのものを即時生成するのではなく、DAM上で必要な **Asset Brief** を作成する。

画像生成AI、ストック検索、ユーザー提供素材は provider として後段へ接続する。DAM Core は特定providerへ依存しない。

## Model

Visual要求を二段に分ける。

### Base Asset Brief

Creative Brief / Content Modelから導出される、媒体・構成戦略に依存しすぎない要求。

例:

- primary visualとして機能する
- audience
- art direction cues
- visual impact requirement
- supplied / missing状態
- provenance
- provider候補

### Pattern-specific Visual Requirements

Composition Strategyから追加される要求。

Poster Overlayでは、単に「ビールの写真」では不足する。

- text overlayを受け入れられる
- headline用negative spaceまたは十分なcontrastがある
- background regionへのcropに耐える
- overlay後もsubjectが壊れない

Editorialでは、独立画像領域として成立することが重要であり、overlay用negative spaceは必須ではない。

## Why

画像内容とレイアウトは独立ではない。Composition Strategyが画像に必要な構図・余白・contrast・crop toleranceを変える。

したがって、Visual Specialistは Art Direction だけから画像promptを一発生成しない。

```text
Creative Brief
      ↓
Content Model
      ↓
Base Asset Brief
      +
Composition Pattern
      ↓
Pattern-specific Visual Requirements
      ↓
Asset Provider
  ├ user asset
  ├ stock search
  └ image generation
      ↓
Asset Evaluation
      ↓
DAM binding
```

## Provenance and Unknowns

提供画像と生成画像を同一視しない。

- user-provided: 元素材を保持
- stock-search: source/license情報を保持
- image-generation: provider/model/prompt等を保持

画像pixelsがない状態ではoverlay legibility等を評価できないため、unknownを明示する。

## Current Implementation

`src/dam_experiment/visual.py`

- `build_asset_brief()`
- `pattern_visual_requirements()`
- `build_visual_plan()`

Generation pipelineでは各Pattern candidateごとにvisual planを作り、SVGと並んで `*-visual-plan.json` を出力する。

## Next

1. Asset Provider interfaceを定義する
2. 実画像をDAM objectへbindingする
3. image dimensions / crop suitabilityを評価する
4. pixel/color analysisからoverlay legibilityを評価する
5. Visual Plan不適合時に別Patternまたは別Asset候補へ戻るloopを実装する
