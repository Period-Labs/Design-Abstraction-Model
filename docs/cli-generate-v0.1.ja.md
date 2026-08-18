# DAM Generate CLI v0.1

Status: Experimental  
Date: 2026-08-15

## Purpose

`dam generate` は Creative Brief から複数の編集可能なデザイン候補を生成し、その判断根拠と評価結果を同時に保存する最初の生成ツールインターフェースである。

## Command

```bash
python scripts/dam.py generate <brief.json> \
  --fixture <dam-fixture.json> \
  --patterns knowledge/patterns \
  --output <directory> \
  --top-k 3
```

## Inputs

### Brief

現行の最小Briefは次を受け取る。

- `intent`
- `medium`
- `art_direction_cues`
- `content_conditions`
- `instruction`

現段階では自然言語だけからこれらを抽出する処理は含まない。Brief interpretation は次フェーズの責務とする。

### Fixture

初期DAM state。現在はA4 Reference Caseを使用する。

### Design Knowledge

`knowledge/patterns/*.json` からPatternを読み込む。

## Outputs

各候補SVGと `result.json` を生成する。

候補ごとに以下を記録する。

- Retrieval ranking and match breakdown
- Pattern ID
- Projection trace
- Initial critique
- Applied repair
- Unresolved evidence gaps
- Final critique
- Output SVG path

## Non-goals

v0.1では次を行わない。

- 単一の普遍的美的スコアによる最終案決定
- 実画像の意味・色・コントラスト解析
- 自然言語のみから完全なCreative Briefを自動構築
- Production quality typography / PDF出力
- GUI編集

## Next Interface

次は次の二つを追加する。

1. `dam brief` — 自然言語・素材情報から構造化Brief候補を作る
2. `dam revise` — 選択したDAM stateへ自然言語で局所変更を加える

最終的には `brief → generate → critique → revise → render` を同じproject state上で扱う。
