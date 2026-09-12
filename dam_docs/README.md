# Design Abstraction Model

Design Abstraction Model（DAM）は、デザインに頻出する構造と関係を、HTML/CSS 実装の前段で扱うためのモデルです。

中心になる概念は Field と Struct です。

Field は視覚表現を適用する領域です。  
Struct は Prime と Affix によって構成される二項の関係構造です。

このリポジトリでは、仕様よりも実例を重視します。

## Documents

- `docs/specification.md`
- `docs/pattern-library.md`
- `docs/roadmap.md`
- `docs/ai-mapping.md`

## Priority

最初に充実させるべきものは Pattern Library です。

Struct は説明だけでは伝わりにくく、実例を見た方が理解しやすいためです。

## Current Status

Draftです。語彙・構造・CSS API・AI推論仕様は今後変更される可能性があります。

## PDM Status (added during model-completion, 2026-09-12)

`dam_docs/` — this whole directory, including `docs/`, `history/`, and
`chat(1).md` — predates PDM adoption in this repository and carries no PDM
document metadata (no `id`/`type`/`status`/`lifecycle`). It is treated as
**legacy, non-canonical source material** per PDM's import-and-migration
guidance (`Period-Labs/Project-Documentation-Model/spec/import-and-migration.md`,
"Legacy material outside the canonical graph"): retained for provenance and
review, not promoted into the canonical documentation graph merely because
it is useful.

- `dam_docs/chat(1).md` is a raw, unreconstructed ChatGPT conversation
  export. It is source media, not a Design Dialogue and not a
  specification, even though it sits next to files with those names.
- `dam_docs/history/` contains pre-repository working notes; see its own
  README for a reliability note on `DAM_Design_History_v2.md`.
- `dam_docs/docs/*.md` (this specification/pattern-library/roadmap/
  ai-mapping/perceptual-scale-hypothesis/presentation-projection-handoff
  set) is the most recent draft corpus but is likewise not yet a PDM
  `specification.core` document and has not been internally audited for
  consistency until now.

The audit and disposition reasoning live in
`docs/design-dialogue/model-completion/2026-09-12-repository-audit-design-dialogue.md`.
The eventual canonical DAM specification (Phase 5 of the model-completion
work order) will live under this repository's `docs/` tree as a properly
typed PDM document; `dam_docs/` will remain as retained legacy evidence
rather than being deleted or silently overwritten.
