# DAM Initial Research Landscape

Status: Research / Provisional  
Date: 2026-08-15

## Purpose

Design Abstraction Model（DAM）の語彙と生成アーキテクチャを、個人的なデザイン感覚だけで固定せず、既存の Graphic Design / Computational Design / Human-AI Co-Creation 研究へ接続するための初期調査。

これは systematic review の完了版ではない。現時点で強い関連性が確認できた研究群を整理し、DAM の研究仮説を更新するための起点とする。

## Initial Findings

### 1. Layout は座標集合より「要素間関係」として扱う価値が高い

Neural Design Network（ECCV 2020）は、graphic layout を pixel synthesis と区別し、構成要素間の mutual relations と user-specified constraints を中心に置く。入力された relation graph を補完し、その graph から layout を生成し、さらに fine-tune する三段構成を採る。

DAM implication:

- Relationship を Core candidate とする方向は研究と整合する。
- Struct を単なる DOM wrapper ではなく relation representation として考えた既存 DAM の方向は維持価値がある。
- ただし relation を Prime/Affix の二項だけに限定する根拠にはならない。

Source:
- Lee et al., "Neural Design Network: Graphic Layout Generation with Constraints", ECCV 2020, Google Research.

### 2. 高次の design operation は絶対座標だけでは失われる

Yang et al.（AAAI 2023）は、bounding box の絶対値予測では repetition のような higher-order design operation が隠れることを指摘し、layout generation を intermediate action sequence prediction として扱う。

DAM implication:

- 最終座標だけでなく「なぜこの配置になったか」を表す operation / relation / dependency が必要。
- repetition、alignment、copy-size 等は render result から独立した設計状態として保持する価値がある。
- Stack の再検証では repetition を明示的に扱う。

Source:
- Yang et al., "Layout Generation as Intermediate Action Sequence Prediction", AAAI 2023.

### 3. Spatial relation graph は controllable generation の実装表現として実績がある

Weng et al.（IJCAI 2023）は user specification と element relationships を spatial graph として符号化し、graph generator と layout decoder を協調させる。

DAM implication:

- DAM の dependency / relationship graph 仮説を優先的に検証する。
- 「image above button」のような explicit relation と、モデルが補完した inferred relation を区別できる provenance が必要。

Source:
- Weng et al., "Learn and Sample Together: Collaborative Generation for Graphic Design Layout", IJCAI 2023.

### 4. Content semantics と Layout は分離できない

Zheng et al.（SIGGRAPH 2019）は visual/textual semantics を入力として content-aware layout を生成し、content と layout structure の相互作用を示す。

DAM implication:

- Content / Semantic Role と Composition を完全に独立した sub-agent として扱う設計は危険。
- Specialist は独立生成器ではなく shared DAM state 上で相互依存を扱う必要がある。
- 「コピー担当」「レイアウト担当」の分離は orchestration boundary であり ontology boundary とは限らない。

Source:
- Zheng et al., "Content-aware Generative Modeling of Graphic Design Layouts", ACM TOG / SIGGRAPH 2019.

### 5. Constraint は生成後の検査項目ではなく生成条件になり得る

NDN、BLT、ORC Layout 等は constraint-aware / controllable layout を中心に据える。ORC Layout は grid と flow を soft/hard constraints で統合し、異なる画面サイズへ一つの specification から適応する。

DAM implication:

- Constraints を first-class model とする。
- preserve / lock は単なる UI 機能ではなく constraint system の一部として設計できる可能性が高い。
- Web responsive extension でも constraint representation を再利用できる可能性がある。

Sources:
- Lee et al., NDN, ECCV 2020.
- Kong et al., "BLT: Bi-directional Layout Transformer for Controllable Layout Generation", ECCV 2022.
- Jiang et al., "ORC Layout: Adaptive GUI Layout with OR-Constraints", CHI 2019.

### 6. Editable graphic generation は現在も主要研究課題

DesignAsCode（2026）は raster image synthesis の非編集性と、abstract layout generation の視覚表現不足を問題として明示し、HTML/CSS を用いた programmatic synthesis、Semantic Planner、Visual-Aware Reflection により structural editability と visual fidelity の両立を狙う。

DAM implication:

- DAM の「editable artifact + intermediate representation」という目的は現在の研究課題と直接重なる。
- Plan → Implement → Reflect は DAM の Research/Model → Renderer → Critic loop と比較検証すべき重要な先行例。
- DAM は HTML/CSS を Core representation に固定せず、DesignAsCode が code-native representation で得た利点と限界を検証する。

Source:
- Liu et al., "DesignAsCode: Bridging Structural Editability and Visual Fidelity in Graphic Design Generation", arXiv:2602.17690, 2026.

### 7. 一方向 Prompt → Output は creative workflow の十分なモデルではない

Lin et al.（2023）は prompt-only interaction を越えた Mixed-Initiative Co-Creativity の design space を検討し、185名の study でより広い interaction configuration が creative / goal-completion metrics で同等以上に評価されること、expertise によって preference が異なること、scrutability と explainability が重要な dimension として現れたことを報告する。

Zhou et al.（2024）は creative design が nonlinear で iterative remixing を含むのに対し、AI tool が linear instruction sequence を強いる問題を指摘する。

DAM implication:

- `create` 一発生成を中心にしない。
- inspect / critique / compare / revise / branch / revert 等を model-level operation として検討する。
- explainability と provenance は後付け UI ではなく design state の要件候補。

Sources:
- Lin et al., "Beyond Prompts: Exploring the Design Space of Mixed-Initiative Co-Creativity Systems", 2023.
- Zhou et al., "Understanding Nonlinear Collaboration between Human and AI Agents: A Co-design Framework for Creative Design", 2024.

### 8. Creative Intent は初期 Brief で固定されない

Creativity and Cognition 2025 の "Creative dialogue: evolving intent in designer-AI workflows" は、creative intent が開始時点で完全に明確とは限らず、中間成果物を評価する過程で進化する点を扱う。

DAM implication:

- Intent は immutable input ではなく versioned design state として扱う必要がある。
- revision が expression だけでなく intent 自体を更新するケースを許容する。
- 「ユーザーの最初の prompt を絶対条件として保持する」設計は避ける。

Source:
- "Creative dialogue: evolving intent in designer-AI workflows", Creativity and Cognition 2025.

### 9. Graphic Design 固有の professional process を無視すると generic / homogenized output になりやすい

De Luca & Berns（DRS 2026）は20名の graphic designer interview を通じて identity design process を調査し、AI研究が graphic design practice を単純化し、generic な利用や graphical artefact の homogenization につながる問題を指摘する。

DAM implication:

- 「AIっぽさ」を単なる画像モデルの style defect として扱わない。
- professional design process の分解と iteration をモデルへ組み込む今回の方向を研究課題として優先する。
- Graphic Design を computer-science 上の layout optimization のみに還元しない。

Source:
- De Luca & Berns, "Mapping the identity design process for AI co-creativity: Interviews with 20 Graphic Designers", DRS 2026, DOI 10.21606/drs.2026.798.

## Updated Core Candidates

初期研究から、次は Core candidate として優先度を上げる。

- Element / Object
- Semantic Role
- Relationship graph
- Hierarchy
- Grouping / Repetition
- Constraint
- Dependency
- Intent
- Content / Asset
- Design operation / transformation
- Provenance
- Confidence
- Evaluation / Reflection
- Version / Revision
- Preserve / Lock

次は重要だが Core / Extension の所属をまだ決めない。

- Typography
- Color
- Space
- Grid
- Art Direction
- Visual rhetoric
- Interaction
- Time / Motion

## Impact on Existing DAM Vocabulary

| Existing term | Current disposition | Reason |
| --- | --- | --- |
| Struct | Revise / Research | relationship abstraction は有望。二項固定は未裏付け |
| Prime | Research | relation の基準点という発想は候補だが hierarchy と混同の可能性 |
| Affix | Research | association role として有用な可能性。一般 relation model と比較が必要 |
| Stack | Revise | repetition/grouping の観察は有効。container と operation を分離する必要 |
| Field | Research | visual region は有効だが segmentation/grouping/layout region 研究と照合が必要 |
| Section | Retain as semantic candidate | HTML section から独立した semantic region として再定義候補 |
| Ornament | Revise | non-semantic 二分では visual rhetoric / brand meaning を失う可能性 |

## Architecture Consequences

初期 architecture を次のように修正して検証する。

```text
Intent / Context / Content
          ↓
 Semantic + Relation Graph
          ↕
 Constraints / Dependencies
          ↕
 Design Operations
          ↓
 Composition / Expression
          ↓
 Renderer
          ↓
 Artifact
          ↓
 Reflection / Evaluation
          └────→ versioned DAM state
```

これは hierarchy を確定するものではない。特に semantic / relation / composition は相互依存する可能性が高く、DAG または graph representation を優先候補とする。

## Research Gaps to Continue

- Gestalt 原則を DAM primitive として直接採用できるか
- visual hierarchy の empirical measurement
- typography の選択・階層・可読性・tone の依存関係
- color / contrast / semantic color / affect
- graphic design critique の評価モデル
- visual rhetoric / semiotics と Ornament 再定義
- art direction の形式表現
- professional graphic design process の phase / activity model
- cross-medium commonality: print / web / motion
- local editing / partial regeneration の state model
- multi-agent specialization が本当に品質向上する条件

## Source Quality Note

今回の初期調査では peer-reviewed conference/journal、大学・研究機関の publication page、著者公開論文を優先した。arXiv preprint は重要な最新研究として含めるが、peer-reviewed evidence と区別して扱う。

次段階では systematic search protocol、inclusion/exclusion criteria、evidence level を明文化する。
