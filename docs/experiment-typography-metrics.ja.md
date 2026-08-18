# Typography Metrics Experiment

Status: Experiment  
Date: 2026-08-15

## Purpose

DAM の Typography を、単なる `font_size` / `line_height` のプロパティ集合ではなく、実際の glyph metrics と layout dependency を持つ領域として扱えるか検証する。

## Design

Typography layout と特定の計測実装を分離するため `MetricsProvider` interface を導入した。

```text
DAM text object
      ↓
Typography authored state
      ↓
MetricsProvider
      ↓
Derived text metrics
      ↓
line wrap / measured height
      ↓
layout dependency
```

現在は deterministic な `HeuristicMetricsProvider` を fallback として持つ。

将来的な provider 候補:

- Browser / Canvas TextMetrics
- SVG / browser layout measurement
- FreeType / HarfBuzz
- OS-native text engine

DAM Core はこれらの特定実装へ依存しない。

## Authored / Derived Separation

次を authored state とする。

- content
- font family intent / reference
- font size
- weight
- line-height policy
- text box width

次を derived state とする候補である。

- glyph / run metrics
- line breaks
- line count
- rendered text height
- overflow / collision

`text_layout()` は derived state を返し、authored geometry を直接変更しない実験とした。

これにより、測定と revision application を分離できる。

## Finding

同一の文字列・font-size・box width でも MetricsProvider が返す glyph width によって line break は変化する。

したがって、従来の文字数ベース reflow は Reference Engine の一時的 approximation に留めるべきである。

DAM v0.1 では、Typography が layout に与える依存を明示しつつ、font metrics 自体を DAM ontology に固定埋め込みしない方向が妥当である。

## Next

1. browser-based real metrics provider spike
2. authored text box と derived rendered box の分離
3. overflow を Validator に追加
4. typography evaluation と Critic の接続
5. Art Direction candidate による typography operation を before/after 比較する
