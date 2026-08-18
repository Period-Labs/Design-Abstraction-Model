# Experiment: Semantic Visual Evidence

Status: Experimental  
Date: 2026-08-16

## Goal

Pixel evidenceでは判断できなかった `subject-occlusion` を、provider-neutralなSemantic Evidenceで解決できるかを確認する。

Semantic Evidenceは検出器そのものではない。顔・人物・商品・ロゴ・主要被写体・salient region等を、normalized box / label / importance / confidence / provider provenanceとしてDAMへ渡す契約である。

## Fixture

`evidence.json` には以下を置く。

- face-1: 右上寄りの重要領域
- product-1: 右下寄りの重要領域

## Case A: Headline overlaps face

```bash
PYTHONPATH=src python scripts/dam.py analyze-semantic \
  experiments/semantic-visual-evidence/evidence.json \
  --overlay-region headline,0.50,0.10,0.42,0.20
```

Expected:

- `subject-occlusion` riskが出る
- face-1とのintersection / semantic coverage / confidenceをtraceできる

## Case B: Headline in semantic-safe region

```bash
PYTHONPATH=src python scripts/dam.py analyze-semantic \
  experiments/semantic-visual-evidence/evidence.json \
  --overlay-region headline,0.02,0.02,0.25,0.12
```

Expected:

- `subject-occlusion` riskは出ない
- semantic safe gridでは左側の未占有領域が高くなる

## Interpretation

Semantic-safeは「文字を置いて美しい場所」という意味ではない。

これは重要被写体を避けるという一軸のEvidenceであり、実際のtext-safe-regionは少なくとも以下を統合して決める必要がある。

- semantic occupancy / subject occlusion
- pixel negative space
- luminance / text contrast
- crop transform
- hierarchy / composition intent
- human preference evidence

## Next

Pixel safe scoreとSemantic safe scoreを同一gridへ投影し、Composition StrategyごとのText Placement Candidateを生成・比較する。
