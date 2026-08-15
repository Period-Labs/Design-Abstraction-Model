# DAM Core Candidate Matrix

Status: Research / Provisional  
Date: 2026-08-15

この表は DAM v0.1 schema の仕様ではない。研究・Corpus・Reference Implementation で検証する概念候補を追跡する。

| Candidate | Role | Current evidence | Existing DAM mapping | Medium scope hypothesis | Status |
| --- | --- | --- | --- | --- | --- |
| Intent | desired communicative / experiential change | Human-AI design research | Purpose discussion | Core | research |
| Context | audience, situation, production environment | design practice / HCI | missing | Core | research |
| Content / Asset | information and source material | content-aware layout research | implicit Prime/Affix content | Core | likely |
| Element / Object | addressable design entity | layout generation literature | Prime/Affix/Ornament | Core | likely |
| Semantic Role | what an element means/does | semantic planning / HTML mapping | partial | Core | research |
| Relationship | relation among elements | NDN / graph layout literature | Struct | Core | strong candidate |
| Hierarchy | importance / reading / semantic ordering | design theory; further empirical research needed | Prime/Affix partly | Core | research |
| Grouping | perceptual/semantic grouping | Gestalt research pending | Field/Stack partly | Core | research |
| Repetition | repeated relation/operation | layout action research | Stack | Core | strong candidate |
| Constraint | hard/soft generation condition | NDN / BLT / ORC | missing | Core | strong candidate |
| Dependency | change propagation relation | architecture hypothesis | missing | Core | research |
| Design Operation | transformation / higher-order action | action-sequence layout research | missing | Core | strong candidate |
| Composition | spatial organization | graphic layout literature | Field/Stack | Core or Static extension | research |
| Expression | visual realization | design practice | Site Base / Decoration | Core interface | research |
| Art Direction | coordinated aesthetic/communicative direction | professional process research pending | missing | Core? | research |
| Provenance | origin of decision / inference | explainability requirement | confidence only | Core | likely |
| Confidence | uncertainty of inference | existing AI Mapping | existing | Core | likely |
| Evaluation | critique / reflection criteria | co-creative/reflection systems | Linter partly | Core | strong candidate |
| Version / Revision | evolving design state | nonlinear co-design research | Refactor partly | Core | strong candidate |
| Preserve / Lock | protected state/attribute | controllability + DAM requirement | missing | Core | strong candidate |
| Typography | type system and text expression | research pending | missing | Core vs extension unresolved | research |
| Color | color relations and semantics | research pending | Decoration only | Core vs extension unresolved | research |
| Space / Grid | spatial rules | layout research | Field/Stack | Static/Web shared? | research |
| Interaction | action/state behavior | HCI | UI discussion | Web/UI extension | likely extension |
| Responsive Behavior | adaptation to viewport/context | ORC etc. | roadmap only | Web/UI extension | likely extension |
| Time | temporal placement/duration | motion research pending | missing | Temporal extension | likely extension |
| Motion | movement/transition | motion research pending | missing | Temporal extension | likely extension |

## Current Structural Hypothesis

DAM は単純な tree より graph representation が適する可能性が高い。

理由:

- element 間に複数種類の relation がある
- content が layout に影響し layout が visual hierarchy を変える
- constraints が複数 object / property を横断する
- local revision では dependency propagation が必要
- provenance / confidence は node だけでなく relation にも必要になり得る

ただし document serialization は tree + references の方が扱いやすい可能性があるため、conceptual graph と storage format を同一視しない。

## Immediate Research Priority

1. Relationship taxonomy
2. Constraint taxonomy
3. semantic vs visual hierarchy
4. grouping / repetition / Gestalt mapping
5. design operation representation
6. revision / preserve / dependency model
7. art direction → lower-level decision dependency
8. evaluation model
