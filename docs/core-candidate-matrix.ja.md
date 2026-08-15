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
| Semantic Group | meaning-based grouping | semantic grouping guidelines | Field/Stack partly | Core | strong candidate |
| Perceptual Group | visually perceived grouping | Gestalt / layout research | Field partly | Core | strong candidate |
| Repetition | repeated relation/operation | layout action research | Stack | Core | strong candidate |
| Semantic Hierarchy | informational importance / structure | semantic grouping; document hierarchy | Prime/Affix partly | Core | strong candidate |
| Reading Order | intended consumption order | document understanding; URL2Video | missing | Core | strong candidate |
| Visual Prominence | perceptual emphasis / salience | hierarchy & emphasis; URL2Video | Prime/Affix partly | Core | strong candidate |
| Constraint | hard/soft generation condition | NDN / BLT / StructuredEdit | missing | Core | strong candidate |
| Dependency | change propagation relation | StructuredEdit + architecture requirement | missing | Core | strong candidate |
| Preserve / Lock | protected state / property | structured editing requirement | missing | Core | strong candidate |
| Design Operation | transformation / higher-order action | action-sequence layout; editing research | missing | Core | strong candidate |
| Composition | spatial organization | graphic layout literature | Field/Stack | Core interface or spatial extension | research |
| Typography | type hierarchy / style / metrics | typography research; TASTE | missing | Core interface likely | strong candidate |
| Color | color relation / semantic and aesthetic function | TASTE; further research required | Decoration only | Core interface? | research |
| Art Direction | coordinated aesthetic / rhetorical direction | visual metaphor / professional workflow | missing | Core upper layer? | research |
| Visual Strategy / Rhetoric | abstract relation between intent and expression | visual metaphor research | missing | Core? | research |
| Expression | visual realization | editable graphic generation | Site Base / Decoration | projection boundary | research |
| Provenance | origin of decision / inference | explainability requirement | confidence only | Core | likely |
| Confidence | uncertainty of inference | existing AI Mapping | existing | Core | likely |
| Evaluation | criterion-specific critique / reflection | TASTE; reflection systems | Linter partly | Core | strong candidate |
| Brief Fidelity / Intent Fit | alignment with requested purpose | TASTE / generative design evaluation | missing | Core evaluation | strong candidate |
| Constraint Satisfaction | hard requirement compliance | StructuredEdit | Linter partly | Core evaluation | strong candidate |
| Version / Revision | evolving design state | nonlinear co-design; closed-loop systems | Refactor partly | Core | strong candidate |
| Space / Grid | spatial rules | layout research | Field/Stack | Static/Web shared? | research |
| Interaction | action/state behavior | HCI | UI discussion | Web/UI extension | likely extension |
| Responsive Behavior | adaptation to viewport/context | responsive layout work | roadmap only | Web/UI extension | likely extension |
| Time | temporal placement/duration | URL2Video | missing | Temporal extension | strong extension candidate |
| Motion | movement/transition | motion research pending | missing | Temporal extension | likely extension |
| Temporal Hierarchy | timing-based prominence / order | URL2Video implication | missing | Temporal extension | research |

## Current Structural Hypothesis

DAM は単純な tree より graph representation が適する可能性が高い。

理由:

- element 間に複数種類の relation がある
- semantic group と perceptual group が一致しない場合がある
- semantic hierarchy / reading order / visual prominence を分離する必要がある
- content が layout に影響し layout が visual hierarchy を変える
- constraints が複数 object / property を横断する
- local revision では dependency propagation が必要
- provenance / confidence は node だけでなく relation / operation にも必要になり得る

ただし document serialization は tree + references の方が扱いやすい可能性があるため、conceptual graph と storage format を同一視しない。

## Existing DAM Vocabulary Status

| Existing term | Current mapping hypothesis | Status |
| --- | --- | --- |
| Section | semantic / structural region | revise |
| Field | perceptual / visual region | revise |
| Struct | named relation pattern / relation subtype | retain and generalize candidate |
| Prime | reference role within one relation | provisional |
| Affix | attached role within one relation | provisional |
| Stack | repeated group / repeated operation | revise |
| Ornament | non-primary informational visual element; rhetorical meaning unresolved | revise |

`Struct = DAM の基本 primitive` は現時点では採用しない。より一般的な Relation / Group / Hierarchy を先に定義し、Struct がその上に成立する pattern かを検証する。

## Evaluation Hypothesis

Critic は単一 aesthetic score を返さない。

初期評価軸候補:

- brief fidelity / intent fit
- semantic clarity
- hierarchy
- typography
- layout / spatial coherence
- color harmony
- visual coherence
- legibility / readability
- constraint satisfaction
- medium fit

TASTE の designer-annotated multi-dimensional evaluation は、この方向の重要な根拠である。ただし評価軸は TASTE をそのまま DAM ontology とせず、目的と媒体に応じて拡張可能にする。

## Immediate Research Priority

1. Relation taxonomy
2. Group taxonomy: semantic / perceptual / structural / repetition
3. semantic hierarchy / reading order / visual prominence
4. Constraint + preserve + dependency model
5. Design operation representation
6. Art Direction / visual rhetoric → lower-level decision dependency
7. Typography representation and evaluation
8. Multi-axis evaluation model
9. medium projection boundary
10. Core skeleton を用いた A4 reference case の manual encoding
