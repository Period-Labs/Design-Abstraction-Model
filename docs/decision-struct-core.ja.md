# Decision: StructをDAM Core概念として採用する

Status: Accepted  
Date: 2026-08-17

## Decision

StructをDAM Core概念として採用する。

Structは、**複数Objectまたは子Structと、それらの間で変換後も保持・再評価すべきRelationを束ねる変換境界**である。

Struct自体は特定媒体の座標、DOM、Timeline primitiveを持たない。媒体固有のRelation semanticsはRelation Adapterへ委譲する。

```text
Struct Core
  ├ definition / members / nesting
  ├ invariant boundary
  ├ transform lifecycle
  └ validation contract
        ↓
Relation Adapter
  ├ HTML/UI
  ├ Paper/SVG
  └ Motion/Timeline
```

## Adoption Scope

実用上の優先順位は同一ではない。

- **HTML/UI: primary adoption target**
  - DOM hierarchy、member order、style、content/role bindingを扱う。
  - DAMからHTML/CSS生成・修正へ接続する主要ユースケースとして優先する。
- **Paper/SVG: supported experimental adapter**
  - relative geometry、size、alignment等の検証に使用する。
  - 現在のA4 generatorとの互換性・研究用途を維持する。
- **Motion/Timeline: supported experimental adapter**
  - temporal offset、duration、track、spatial/style relationを扱えることを確認済み。
  - 現時点で製品優先度はHTML/UIより低い。

Cross-medium成立を理由に各媒体を同じ優先度で実装することはしない。

## Core Contract

Coreは次を責務とする。

1. Struct Definitionの解決
2. Object / child Struct memberの解決
3. nested Structのleaf展開
4. cycle / missing referenceの拒否
5. Relation Adapterによるcapture
6. Struct-level transform requestの委譲
7. transform後のinvariant validation
8. invariant violation時の変更拒否
9. provenance / traceの返却

媒体固有の「何を保存すべきか」「どう変換するか」はCoreに入れない。

## Relation Adapter Contract

各Adapterは以下の契約を実装する。

- `medium`
- `capture(model, struct, leaf_ids)`
- `transform(model, captured, request)`
- `validate(before_model, after_model, captured)`

Core CaptureはAdapterのEvidenceをopaqueな `relation_evidence` として保持する。

これにより、新媒体を追加してもCore schemaへ媒体固有fieldを追加せずに済む。

## Hierarchy Rules

- Parent Struct transformはdescendant leafへ伝播できる。
- Child Structは独立したinvariant boundaryとして再検証される。
- Child-only editはancestor invariantを破壊する場合、拒否またはrecompose対象とする。
- Struct参照cycleは無効。
- 同一leafを重複参照した場合、Coreのtransform対象としては一度だけ解決する。

## Roleとの区別

CTA、headline、caption、price等はSemantic / Functional Roleであり、Structではない。

Roleを持つObject群が、変換時にも保存すべき独立したRelation集合を形成するとき、その集合をStructとして定義できる。

## Evidence

Core採用前に以下を検証した。

- Poster Overlay: Headline + Date
- Image + Caption
- Brand Lockup: Logo mark + Wordmark
- nested Struct: Card contains Brand Lockup
- HTML/UI Card cross-medium case
- Motion/Timeline cross-medium case
- Struct内部/外部Relation境界
- Object個別編集との競合

`Price + CTA` はRoleとStructを混同した反例として撤回し、分類修正のEvidenceとして保持する。

## Implementation

Core:

- `src/dam_experiment/struct_core.py`

Adapters:

- `src/dam_experiment/struct_adapters.py`
- existing experimental implementations:
  - `structs.py`
  - `html_structs.py`
  - `motion_structs.py`

Validation:

- `tests/test_struct_core.py`
- existing medium-specific tests

## Consequences

Composition StrategyはObjectだけでなくStructを配置・変換できる。

Design Knowledge Patternは、特定条件で適するStructやComposition Strategyを検索対象にできる。

Critic / Repairは、Struct invariantを壊すObject単独修正よりStruct-level repairを優先できる。

HTML生成では、Card、Brand Lockup、Navigation group等を単なるDOM断片ではなく、保存Relationを持つDesign Unitとして扱える。

## Follow-up

次段階ではHTML/UIを優先し、StructをComposition ProjectionおよびHTML renderer/generatorへ接続する。

Paper/SVGとMotion/TimelineはCore Contract適合を維持するが、追加機能は具体的な需要が出るまで優先しない。
