# DAM Design History (Source Material)

Status: non-authoritative, retained source evidence. This disposition is a
recorded Outcome of
`docs/design-dialogue/model-completion/2026-09-12-repository-audit-design-dialogue.md`,
not a standalone decision — see that document for the reasoning and for how
this directory relates to the rest of `dam_docs/` and to `dam_docs/chat(1).md`.

These three files are working discussion logs written before this repository
existed. They are **not specifications** and are not canonical.

- `DAM_Design_History_Draft.md` — earliest English-language draft log.
- `DAM_Design_History_v2.md` — Japanese working notes, second iteration.
  **Lower reliability notice**: in the source conversation
  (`dam_docs/chat(1).md`, around line 14256), the author reviewed this file
  and stated it was partly invented ("なかなか創作してるね") rather than an
  accurate account, and requested a redo. Treat specific claims in v2 as
  unverified unless corroborated by v3 or by `chat(1).md` directly.
- `DAM_Design_History_v3.md` — Japanese working notes, the requested redo of
  v2, closest in time to the current `dam_docs/docs/` corpus.

Provenance: recovered from a local working copy that predated this
repository's git history; no original commit timestamps exist. Content is
reproduced verbatim (untranslated, unedited) to avoid destroying the
original reasoning chronology.

Do not treat statements in these files as authoritative. Where they conflict
with `dam_docs/docs/specification.md`, with `dam_docs/chat(1).md`, or with
each other, that conflict is exactly the kind of material the
model-completion audit must surface — see the repository-audit Design
Dialogue for specific instances (e.g. the Struct binary-vs-relational
tension, the dropped "Space" top-level concept, the dropped "Qualifier"
naming candidate).
