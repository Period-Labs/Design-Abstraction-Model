# DAM Decisions

Status: Active  
Date: 2026-08-15

## D-001 — DAM を HTML/CSS 専用モデルに限定しない

Decision: Adopted

DAM は特定実装の classing model ではなく、媒体・実装形式から独立した design intermediate representation を目指す。

HTML/CSS は重要な projection target であり、既存資産は Web Extension / Analyzer / Linter / Refactor として継承する。

## D-002 — 既存 DAM 語彙を即時確定しない

Decision: Adopted

Struct / Prime / Affix / Stack / Field / Section / Ornament は削除しないが、既存研究との照合が終わるまで provisional とする。

特に Struct = Prime + Affix の二項固定は未確定。

## D-003 — 研究知見を経験的直感より優先する

Decision: Adopted

個人のデザイン経験は observation / hypothesis として保持する。仕様化の根拠は一次研究、確立した専門知見、Corpus validation を優先する。

## D-004 — 研究と生成ツールを一つの開発サイクルにする

Decision: Adopted

DAM を理論だけで完成させない。Research → Model → Reference Implementation → Evaluation → Model revision を反復する。

生成ツールは DAM の Reference Implementation とする。

## D-005 — 最初の Reference Implementation は紙一枚物

Decision: Adopted

最初の実証範囲を static single-page graphic に限定する。初期 benchmark は A4 縦等を想定する。

これは DAM を Print 専用にする判断ではない。

## D-006 — GUI を MVP 要件にしない

Decision: Adopted

最終的には graphical tool を想定するが、初期は CLI / non-graphical interface で model、generation、revision の成立を検証する。

## D-007 — 一発生成を中心設計にしない

Decision: Adopted

Create → Critique → Revise → Compare / Variant の反復を中心とする。

自然言語による局所修正と、変更対象外要素の preserve / lock を MVP の中核要件とする。

## D-008 — 成果物ではなく DAM を継続的 design state とする

Decision: Provisional Adopted

SVG / HTML 等の成果物は DAM state の projection とする。revision history、constraints、dependencies、intent の変化を DAM 側で保持する方向を検証する。

研究により code-native artifact 自体を source of truth とする方が優位と判明した場合は再検討する。

## D-009 — Agent 構成を ontology より先に固定しない

Decision: Adopted

Copy / Visual / Typography / Layout / Critic 等の specialist は有力候補だが、独立した agent 数や境界を先に決めない。

研究と reference implementation から、独立調整可能な設計領域と依存関係を特定して決める。

## D-010 — Core + Medium Extensions は仮説として検証する

Decision: Provisional Adopted

Print / Web / Motion で共通する Core が存在し、responsive / interaction / time 等を extension として追加できるという仮説を置く。

紙と動画で共通の配置感覚が働くという実務観察は、この仮説の observation として扱うが証拠とはしない。

## D-011 — Relationship / Constraint / Dependency を優先研究対象とする

Decision: Adopted for research priority

初期文献調査では、graphic layout generation において element relations、graphs、constraints、higher-order operations が繰り返し重要視されている。

そのため DAM v0.1 schema を設計する前に、この3領域を重点的に研究する。

## D-012 — Creative Intent を immutable brief としない

Decision: Provisional Adopted

creative intent は中間成果物の評価によって変化し得るため、versioned state として扱う方向を検証する。
