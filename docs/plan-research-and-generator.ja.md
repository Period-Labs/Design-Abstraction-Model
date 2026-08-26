# DAM Research and Generator Development Plan

Status: Active Plan  
Date: 2026-08-15

## Goal

最終成果物は、Creative Brief と素材から Design Abstraction Model（DAM）を構築し、編集可能なデザイン成果物を生成・評価・局所修正できる生成ツールとする。

初期製品は GUI を要件としない。CLI または同等の非グラフィカルインターフェースで中核仮説を検証する。将来的な GUI は DAM と生成エンジンの上に構築する。

## Evidence Policy

仕様は個人の感覚から確定しない。

優先順位:

1. 一次研究、再現可能な研究知見、標準
2. 確立した専門実務
3. Corpus / 実装実験の結果
4. 経験的 observation / intuition

経験から得た「紙と動画で同じ配置感覚が働く」等の観察は、媒体横断 Core を探索する hypothesis として扱い、根拠は別途研究から得る。

## Research Questions

中心課題は次である。

> 媒体を越えてデザインを構成する概念は何か。それらはどのような依存関係を持ち、媒体固有の概念はどこから分岐するか。

副課題:

- グラフィックデザインを構成する primitive / relationship は何か
- semantic role、information hierarchy、visual hierarchy はどう関係するか
- Gestalt 原則は機械操作可能な関係としてどう表現できるか
- typography / color / space / composition の判断を上位 intent とどう接続するか
- art direction / taste / tone をどのように design decisions へ展開できるか
- design critique を機械評価へどこまで変換できるか
- editable design representation に関する既存研究は何を採用できるか
- Print / Web / UI / Motion に共通するものと固有のものは何か
- Human-AI co-creation で局所変更と preserve/lock をどう扱うべきか

## Research Domains

最低限、以下を横断調査する。

- Graphic Design theory
- Typography
- Gestalt / visual perception / cognitive psychology
- Information Design / visual hierarchy
- Semiotics / visual rhetoric
- Color theory and perception
- Layout / computational layout
- Advertising / communication design
- HCI / Human-AI co-creation
- Design systems
- Computational Design / generative design
- Editable graphic generation / program synthesis
- Web / UI representation
- Motion graphics / temporal visual communication

## Research Record

採用候補の知見は可能な限り次の単位で記録する。

```text
Concept
├─ definition
├─ source / evidence
├─ evidence level
├─ inputs
├─ outputs
├─ affects
├─ affected_by
├─ constraints
├─ evaluation
├─ medium scope
├─ DAM mapping
└─ status
```

既存 DAM 語彙と一致しない研究概念を無理に Struct / Field 等へ当てはめない。

## Development Cycle

```text
Research
   ↓
Model hypothesis
   ↓
Machine-readable DAM
   ↓
Reference implementation
   ↓
Generation / Revision experiment
   ↓
Evaluation
   ↓
Model failure / evidence gap
   └──────────────→ Research
```

研究とツール開発を別プロジェクト化しない。生成ツールを DAM の Reference Implementation とし、実装でモデルを反証できるようにする。

## Phase 0 — Documentation Migration and Audit

- 初期 `dam_docs/` を source material として保持
- 正規 Documentation を `docs/` 直下へ作成
- 初期仕様の確定事項と仮説を分離
- Struct / Prime / Affix / Stack / Field / Ornament を provisional として監査
- 旧 roadmap を現行計画から分離

Exit criteria:

- 現行 DAM の採用候補・再検証対象・不足領域が追跡可能
- 新しい研究・生成構想が正規文書に記録されている

## Phase 1 — Systematic Research

既存知見を収集し、概念を DAM 候補へマッピングする。

初期重点:

1. visual hierarchy / Gestalt / grouping
2. layout representation / computational layout
3. editable graphic design generation
4. typography and information hierarchy
5. art direction / style / visual rhetoric
6. cross-medium representation

Exit criteria:

- Core candidate concepts に複数の独立した根拠がある
- 現行 DAM 語彙の retain / revise / supersede 候補が明示される
- 未解決論点が Research Backlog に残る

## Phase 2 — DAM v0.1 Schema

研究結果から machine-readable representation を定義する。

最低要件:

- object / semantic role
- relationships
- hierarchy / grouping
- visual properties
- constraints
- dependency
- source / confidence
- lock / preserve
- medium extension mechanism

Exit criteria:

- 同一 design state を serialize / deserialize できる
- renderer に依存しない
- 意味的な局所変更を差分として表現できる

## Phase 3 — Static Graphic Reference Implementation

対象を紙一枚物へ限定する。

初期 benchmark は A4 縦の告知・販促物等とする。

入力:

- Creative Brief
- copy / required information
- logo
- image assets
- audience / purpose
- art direction instruction
- production constraints

出力:

- DAM document
- editable SVG
- preview
- critique report

SVG は初期候補であり、研究・実装上の理由があれば変更する。

Exit criteria:

- brief から一枚物を生成できる
- text / image / shape 等が編集可能な状態で残る
- DAM と renderer output の対応を追跡できる

## Phase 4 — Local Revision and Critique

一発生成との差を検証する中心フェーズ。

例:

- 「商品をもっと主役に。ただしコピーと写真は変更しない」
- 「高級すぎる。もう少し親しみを出す」
- 「書体だけ比較したい」

要求:

- instruction を design-level change へ解釈する
- preserve / lock を尊重する
- 依存する属性だけを再評価する
- before / after の DAM diff を残す
- Critic が intent fit / hierarchy 等を再評価する

Exit criteria:

- 指定された非対象要素が保持される
- 変更理由と影響範囲を追跡できる
- 全体再生成なしで意味のある改善が可能

## Phase 5 — Specialist Reasoning

必要性が実証された領域から specialist を分離する。

候補:

- Director / Integrator
- Copy / Content
- Visual
- Typography
- Layout / Composition
- Critic

Agent 数を先に決めない。独立調整可能性と依存関係から境界を決める。

## Phase 6 — Web Projection

Static Graphic で得た DAM Core を Web に投影し、Core の汎用性を反証する。

追加候補:

- responsive constraints
- interaction
- state
- navigation
- accessibility

出力候補:

- semantic HTML
- CSS
- assets

既存 DAM の HTML/CSS Analyzer / Linter / Refactor 構想もここへ接続する。

## Phase 7 — Temporal Projection

動画 / Motion Graphics へ拡張し、時間軸を Extension として扱えるか検証する。

追加候補:

- time
- duration
- entrance / exit
- transition
- movement
- synchronization
- temporal hierarchy

## Initial CLI Hypothesis

名称・syntax は未確定。

```bash
dam create brief.md --medium print-a4
dam critique project/
dam revise project/ --instruction "商品をもっと主役に。ただしコピーと写真は変更しない"
dam variants project/ --target typography --count 4
dam render project/ --target svg
```

## MVP Definition

> Creative Brief と素材から DAM を構築し、編集可能な A4 デザインを生成する。自然言語による局所修正を行っても、指定された非対象要素を保持できる非 GUI 生成ツール。

MVP の成功条件は「AIらしくない美しい画像が一発で出ること」ではない。

- design state が構造化されている
- reasoning と成果物が分離されている
- 局所編集できる
- preserve / lock が機能する
- Critique → revision loop が成立する
- renderer を交換できる

ことを優先する。

## Next Actions

1. 文献調査プロトコルと source quality 基準を定義する
2. 現行 DAM 語彙を研究概念へ照合する
3. Research Backlog を作る
4. Core candidate matrix を作る
5. DAM v0.1 schema の前に A4 reference cases を数件選定する
6. schema と renderer の小規模 spike を行う
