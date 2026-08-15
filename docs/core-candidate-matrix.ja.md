# DAM Core Candidate Matrix

Status: Research / Provisional  
Date: 2026-08-15

この表は DAM v0.1 schema の仕様ではない。研究・Corpus・Reference Implementation で検証する概念候補を追跡する。

| Candidate | Role | Current evidence | Existing DAM mapping | Medium scope hypothesis | Status |
| --- | --- | --- | --- | --- | --- |
| Intent | desired communicative / experiential change | Human-AI design research; brief fidelity evaluation | Purpose discussion | Core | strong candidate |
| Context | audience, situation, production environment | design practice / HCI | missing | Core | likely |
| Content / Asset | information and source material | content-aware layout; URL2Video | implicit Prime/Affix content | Core | likely |
| Element / Object | addressable design entity | layout / editable design literature | Prime/Affix/Ornament | Core | strong candidate |
| Semantic Role | what an element means/does | semantic grouping; semantic planning / HTML mapping | partial | Core | strong candidate |
| Relationship | relation among elements | NDN / graph layout / semantic grouping | Struct | Core | strong candidate |
| Relation Pattern | reusable named combination of relations | A4 reference case; existing Struct patterns | Struct | Core pattern layer | strong candidate |
| Semantic Group | meaning-based grouping | semantic grouping guidelines | Field/Stack partly | Core | strong candidate |
| Perceptual Group | visually perceived grouping | Gestalt / layout research | Field partly | Core | strong candidate |
| Region | compositional/perceptual area spanning objects/groups | A4 reference case; visual segmentation literature | Field | Core or spatial extension | strong research candidate |
| Repetition | repeated relation/operation | layout action research | Stack | Core | strong candidate |
| Semantic Hierarchy | informational importance / structure | semantic grouping; document hierarchy | Prime/Affix partly | Core | strong candidate |
| Reading Order | intended consumption order | document understanding; URL2Video | missing | Core | strong candidate |
| Visual Prominence | relative perceptual emphasis | TASTE; hierarchy studies; A4 reference case | Prime/Affix partly | evaluated Core property | strong candidate |
| Comparative Relation | relative dominance/competition/cooperation | A4 reference case | missing | Core | research |
| Constraint | hard/soft generation condition | NDN / BLT / StructuredEdit | missing | Core | strong candidate |
| Dependency | change propagation relation | StructuredEdit + architecture requirement | missing | Core | strong candidate |
| Preserve / Lock | protected state / property | structured editing requirement | missing | Core | strong candidate |
| Design Operation | transformation / higher-order action | action-sequence layout; editing research | missing | Core | strong candidate |
| Authored State | explicitly chosen/stored design decision | A4 reference case | missing | Core | research |
| Derived / Evaluated State | properties inferred from rendered result | A4 reference case; evaluation research | missing | Core | strong research candidate |
| Composition | spatial organization | graphic layout literature | Field/Stack | Core interface or spatial extension | research |
| Typography | type hierarchy / style / metrics | font-pair research; TASTE; StructuredEdit | missing | Core interface likely | strong candidate |
| Color | color relation / semantic and aesthetic function | TASTE; further research required | Decoration only | Core interface? | research |
| Art Direction | coordinated aesthetic / rhetorical direction | aesthetics research; professional workflow; evidence distributed | missing | reasoning context / Core upper layer | strong research candidate |
| Visual Strategy / Rhetoric | abstract relation between intent and expression | visual metaphor / design theory research | missing | Core? | research |
| Expression | visual realization | editable graphic generation | Site Base / Decoration | projection boundary | research |
| Provenance | origin of decision / inference | explainability requirement | confidence only | Core | likely |
| Confidence | uncertainty of inference | existing AI Mapping | existing | Core | likely |
| Evaluation | criterion-specific critique / reflection | TASTE; semantic grouping metrics | Linter partly | Core | strong candidate |
| Brief Fidelity / Intent Fit | alignment with requested purpose | TASTE / generative design evaluation | missing | Core evaluation | strong candidate |
| Constraint Satisfaction | hard requirement compliance | StructuredEdit | Linter partly | Core evaluation | strong candidate |
| Version / Revision | evolving design state | nonlinear co-design; closed-loop systems | Refactor partly | Core | strong candidate |
| Space / Grid | spatial rules | layout research | Field/Stack | Static/Web shared? | research |
| Interaction | action/state behavior | HCI | UI discussion | Web/UI extension | likely extension |
| Responsive Behavior | adaptation to viewport/context | ORC / responsive layout work | roadmap only | Web/UI extension | likely extension |
| Time | temporal placement/duration | URL2Video | missing | Temporal extension | strong extension candidate |
| Motion | movement/transition | motion research pending | missing | Temporal extension | likely extension |
| Temporal Hierarchy | timing-based prominence / order | URL2Video implication | missing | Temporal extension | research |

## Current Structural Hypothesis

DAM は単純な tree より graph representation が適する可能性が高い。

理由:

- element 間に複数種類の relation がある
- semantic group と perceptual group が一致しない場合がある
- semantic hierarchy / reading order / visual prominence を分離する必要がある
- visual prominence は単独 object property ではなく相対・評価的性質を含む
- content が typography / geometry に影響し、layout が visual hierarchy を変える
- constraints が複数 object / property を横断する
- local revision では dependency propagation が必要
- provenance / confidence は node だけでなく relation / operation にも必要になり得る
- authored state と rendered artifact から導かれる evaluated state を分ける必要がある可能性が高い

ただし document serialization は tree + references の方が扱いやすい可能性があるため、conceptual graph と storage format を同一視しない。

## Existing DAM Vocabulary Status

| Existing term | Current mapping hypothesis | Status |
| --- | --- | --- |
| Section | semantic / structural region | revise |
| Field | Region / perceptual-compositional region | revise, concept likely survives |
| Struct | named relation pattern / composite relation | retain and generalize candidate |
| Prime | reference role within one relation pattern | provisional |
| Affix | attached role within one relation pattern | provisional |
| Stack | repetition + grouping + spatial arrangement pattern | revise |
| Ornament | non-primary informational visual element; rhetorical meaning unresolved | revise |

`Struct = DAM の基本 primitive` は採用しない。一般的な Relation / Group / Hierarchy を先に定義し、その上に Struct 相当の Relation Pattern が成立する構造を検証する。

A4 Reference Case では `offer-value + offer-target` と `CTA label + QR` がいずれも旧 Struct 的に見える一方、意味関係は異なることが確認された。したがって Prime/Affix だけで両者を同型とみなすのは過剰抽象化の可能性がある。

## Evaluation Hypothesis

Critic は単一 aesthetic score を返さない。

初期評価軸候補:

- brief fidelity / intent fit
- content correctness
- semantic clarity
- grouping coherence
- reading order
- visual hierarchy
- typography
- layout / composition
- color harmony / contrast
- medium fit
- constraint satisfaction
- consistency

一部は authored state から検証可能だが、visual prominence、balance、density、grouping coherence 等は rendered result から導く evaluated property になる可能性がある。

## Art Direction Hypothesis

Art Direction は固定 render token 集ではなく reasoning context として保持する。

```text
Art Direction
  ↓
context + references + brand/medium constraints
  ↓
candidate design operations
  ↓
rendered result
  ↓
multi-axis evaluation
```

高次方向性から具体属性への普遍的 lookup table は現時点で採用しない。

## Immediate Next Priority

研究の広範な探索より Reference Implementation に比重を移す。

1. A4 case に Region を導入して再記述
2. geometry / typography を具体化した layout representation を作る
3. text wrapping と dependency propagation を検証
4. visual prominence 等の derived evaluation を試す
5. preserve / hard / soft constraint の衝突例を作る
6. local revision の before/after DAM diff を作る
7. その破綻から schema v0.1 を修正する

Art Direction / color / medium boundary の研究は、Reference Case で必要になった箇所を追加調査する。
