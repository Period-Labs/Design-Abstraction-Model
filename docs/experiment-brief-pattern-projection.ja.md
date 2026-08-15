# Experiment: Brief → Design Knowledge → Pattern Projection → SVG

Status: Experimental  
Date: 2026-08-15

## Purpose

Design Knowledge Base が単なる保存先ではなく、実際の生成フローで利用できるかを確認する。

## Pipeline

```text
Structured Creative Brief
        ↓
Pattern Retrieval
        ↓
Contextual Fit Ranking
        ↓
Composition Strategy Projection
        ↓
DAM State
        ↓
SVG Renderer
        ↓
Visible Candidates
```

## Experiment

同一のA4イベントfixtureに対して2種類のBriefを与えた。

### Visual-first

写真を主役にし、第一印象とポスター的な強さを優先する。

Retrievalでは Poster / Visual Overlay が1位となり、そのPatternを現在の素材へprojectionしてSVGを生成できた。

### Information-first

情報の理解、reading order、落ち着いたeditorialな構成を優先する。

Retrievalでは Editorial が1位となり、同一素材から別のComposition Strategyへprojectionできた。

## Findings

### 1. Pattern Retrieval と Projection は分離する

Patternが現在のBriefに適していることと、そのPatternを現在のcanvas/objectへ具体化することは別問題である。

したがって、DAM Engineでは次を分離する。

- Retrieval: どのDesign Knowledge Patternが適合するか
- Projection: Patternを現在のcontent / constraints / mediumへどう具体化するか
- Rendering: projected DAMをどの形式へ出力するか
- Evaluation: 出力結果が目的を満たすか

### 2. Knowledge Pattern はTemplateではない

現在のprojection実装は実験上explicit mappingを使用しているが、Patternそのものは固定geometryではない。

PatternはIntent、Strategy、Applicability、Trade-off、Evidenceを保持し、Projection層が具体的なdocument dimensionsやcontent量に合わせて実現する。

### 3. Retrieval Score とDesign Qualityは異なる

高いRetrieval Scoreは、そのPatternがBriefに適していることを示すだけであり、projection後の成果物が良いことを保証しない。

今後は、Projection後にDerived Visual State / Validator / Criticを通す必要がある。

## Repository Experiment

`experiments/a4-brief-to-svg/`

- `briefs.json`
- `fixture.json`
- `run.py`
- `results.json`
- `index.html`
- `outputs/*.svg`

## Next

次の実験ではRetrieval上位Patternを1件だけ採用せず、top-kをprojectionし、render後のCriticで再rankingする。

これにより、

```text
Brief fit
    ×
Rendered result quality
    ×
Constraint satisfaction
```

を分離した二段階選択へ進む。
