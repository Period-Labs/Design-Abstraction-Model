# Visual Asset Planning Experiment

## Purpose

同じCreative Brief / Content Modelでも、Composition Patternによって必要な画像条件が変わることを確認する。

画像そのものは生成しない。Visual Specialistが作るAsset BriefとPattern-specific requirementsを比較する。

## Case

Intent:

- primary visualを主役にする
- first impression impactを高める

Audience:

- young adults

Primary visual:

- required but missing

## Expected Difference

### Poster / Visual Overlay

- text overlayに耐える
- headlineを置けるnegative spaceまたはcontrast
- 大きな背景regionへのcrop tolerance
- overlayによるsubject occlusion評価が必要

### Editorial

- 独立したimage regionで成立する
- text columnとのvisual balance
- column regionへのcrop tolerance
- overlay用negative spaceは必須ではない

## Meaning

`ビールイベントなのでビール写真` のようなsubject指定だけではDesign Asset Briefとして不足する。

画像の役割は内容だけでなくComposition Strategyと相互依存するため、Visual SpecialistはPattern Projectionの後または候補PatternごとにAsset requirementを作る。

実装:

- `src/dam_experiment/visual.py`
- `src/dam_experiment/assets.py`
- `tests/test_visual_plan.py`
- `tests/test_assets.py`
