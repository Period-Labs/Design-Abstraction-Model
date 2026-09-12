---
pdm_version: "0.1"
id: dam-model-completion-repository-audit
name: DAM Model Completion — Repository Audit
slug: dam-model-completion-repository-audit
type: design.dialogue
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations: []
---

# DAM Model Completion — Repository Audit

This is Phase 1 of the DAM model-completion work order
(`docs/design-dialogue/model-completion/2026-09-12-dam-model-completion-work-order.md`).
It follows the PDM `design.dialogue` type
(`Period-Labs/Project-Documentation-Model/spec/document-types/design-dialogue.md`).

This document is exploratory and non-normative. Nothing here overrides
`dam_docs/docs/specification.md` or any future canonical DAM specification.
Where this audit reaches a durable conclusion, that conclusion is recorded
under **Canonicalization**, not asserted as fact in the Exploration section.

## Context

Design Abstraction Model (DAM) exists to abstract recurring design
structures and relations prior to HTML/CSS or other implementation
projections. The current working vocabulary is Section, Field, Struct,
Prime, Affix, Stack, and Ornament.

At the start of this audit, the repository
(`Period-Labs/Design-Abstraction-Model`) contained:

- `dam_docs/README.md`
- `dam_docs/docs/specification.md`
- `dam_docs/docs/pattern-library.md`
- `dam_docs/docs/roadmap.md`
- `dam_docs/docs/ai-mapping.md`
- `dam_docs/docs/perceptual-scale-hypothesis.md`
- `dam_docs/docs/presentation-projection-handoff.md`
- `dam_docs/chat(1).md` (14,459-line raw ChatGPT export, the origin
  conversation for DAM)
- `dam_initial_docs.zip` (an archived snapshot of the initial `dam_docs/`
  set, identical in content to what is already unpacked)
- `docs/design-dialogue/model-completion/2026-09-12-dam-model-completion-work-order.md`

None of this material carries PDM document metadata (`id`/`type`/`status`/
`lifecycle`). None of it had been cross-checked for internal consistency.

During repository setup for this work order, a separate local working copy
of this project (predating this repository's git history) was found to
contain three additional files not present anywhere in git history:
`DAM_Design_History_Draft.md`, `DAM_Design_History_v2.md`, and
`DAM_Design_History_v3.md`. Per instruction, these were not discarded. They
were copied verbatim into `dam_docs/history/` for use as source evidence in
this audit, and their disposition is formalized below rather than assumed.
A fourth candidate — a duplicate ChatGPT export bundle
(`20260702_1749_ウェブデザイン抽象化/`) found in the same local copy — was
confirmed byte-for-byte identical (in its Markdown form) to the already-
tracked `dam_docs/chat(1).md` and its asset manifest was empty; it added no
new information and was not imported.

A background review agent was used to search `dam_docs/chat(1).md` for
material relevant to this audit (terminology history, rejected ideas,
contradictions) because the file is too large to read in full within this
session efficiently. Its report is treated as **raw-source-derived
Exploration input requiring citation and spot-verification**, not as an
accepted finding by itself — several of its line-number citations were
independently re-read and verified below; where verification changed the
interpretation, that is noted explicitly.

## Question

Two tightly coupled questions:

1. What is the current state of authority, contradiction, terminology
   drift, and evidentiary gaps across the DAM source corpus, prior to any
   model-completion revision?
2. Given that `dam_docs/` (including the newly recovered history files and
   the raw chat transcript) predates PDM adoption, how should this legacy
   material be classified and positioned relative to the canonical PDM
   documentation graph — in a way that (a) preserves the original text,
   (b) does not treat any of it as canonical specification, (c) is
   identifiable as source/historical evidence, and (d) is traceable from a
   Design Dialogue as a citation source?

## Exploration

### 0. Legacy material disposition (repository structure)

`dam_docs/` as a whole predates PDM adoption in this repository. Per PDM's
import-and-migration guidance, a project may keep "project-specific
non-canonical material outside the canonical PDM graph when it is useful to
retain but does not justify a registered document type," and legacy
material may be "retained... when needed for provenance, review, or
historical interpretation," provided it is given "an explicit
non-authoritative disposition." Verification-and-evidence guidance
similarly allows raw evidence to be "retained outside the Documentation
tree" without prescribing a specific location.

Applying this:

- `dam_docs/docs/*.md` (specification, pattern-library, roadmap,
  ai-mapping, perceptual-scale-hypothesis, presentation-projection-handoff)
  is the most recent draft corpus. It is evidence for, but not yet, a PDM
  `specification.core` document. Its directory name (`dam_docs/docs/`)
  collides in spelling with this repository's actual canonical root
  (`docs/`), which is itself a naming-collision risk worth flagging (see
  §10).
- `dam_docs/chat(1).md` is raw conversation source media — origin evidence,
  never itself a Design Dialogue and never itself a specification,
  regardless of adjacency to files that use those words.
- `dam_docs/history/*.md` are pre-repository reconstructed working notes —
  a step above raw transcript (already prose, not transcript) but still not
  canonical, and of uneven reliability (see §9).

None of this justifies inventing a repository-local PDM type. The decision
recorded in Outcomes/Canonicalization below is to keep all of it in place
under `dam_docs/`, unmoved, and instead make its non-authoritative status
explicit in-repo (`dam_docs/README.md`, `dam_docs/history/README.md`) and
in this Design Dialogue, which is the traceable citation source going
forward. The canonical DAM specification produced in Phase 5 will be a new,
separately named document under this repository's `docs/` tree (not a move
or rename of `dam_docs/docs/specification.md`), so that `dam_docs/` can
remain untouched as evidence rather than needing to be reinterpreted after
the fact.

### 1. Statements that appear currently authoritative

`dam_docs/docs/specification.md` presents, without qualification, in its
main body:

- Section, Field, Struct, Prime, Affix, Stack, Ornament as the complete
  current vocabulary, each with a stated definition and a stated
  non-definition (e.g. "Prime は『最も重要なもの』ではない").
- A five-layer CSS stack: DAM class → Base CSS → Site Base CSS → Site
  Decoration CSS → CSS Library.
- A `<meta name="dam-version">` / `dam-profile` metadata convention.

`dam_docs/docs/ai-mapping.md` presents a seven-step AI inference procedure
(Section/Field → Struct → Prime/Affix → Stack → Ornament → HTML → CSS API)
and a confidence-scoring convention as though settled, alongside Linter
rules and a three-tier Refactor safety classification (Safe / Review
Required / Unsafe).

These read as authoritative but neither file carries a lifecycle marker
(`draft` vs `active`), and specification.md's own closing "保留事項"
(pending items) section directly contradicts the certainty of its opening
definitions (see §2). Authority here is asserted by document title and
prose confidence, not by any explicit acceptance marker.

### 2. Duplicated or conflicting definitions

The most material contradiction found is internal to a single file:

`dam_docs/docs/specification.md` defines Struct in its "基本語彙" section
as "Prime と Affix によって構成される**二項**の関係構造です" (a **binary**
relational structure) — stated as the definition, not as a hypothesis. The
same file's closing "保留事項" section then lists as still open: "Struct
を『二項構造』として固定するか、『関係構造』として拡張可能にするか"
(whether to fix Struct as binary or open it to a general relational
structure). The document asserts a definition and, four sections later,
admits the defining property of that definition is unresolved.

This is not an isolated slip. The same tension recurs across every layer of
source material examined:

- `dam_docs/history/DAM_Design_History_v2.md` (lines 87–111): traces
  Struct's definition through "最小単位" → "二項構造" → "Prime と Affix" →
  "二項ではなく関係では？" → "Prime と Affix によって成立する関係構造,"
  explicitly ending with "ここはまだ完成ではありません。『二項』で定義すべ
  きか、『関係』で定義すべきかは継続検討です" (still under discussion).
- `dam_docs/history/DAM_Design_History_v3.md` (lines 35–84): same
  trajectory, same non-resolution.
- `dam_docs/chat(1).md`, verified directly:
  - lines ~9365–9402: the assistant argues against binary-first framing and
    proposes a Prime-centered structure that can take more than one Affix
    (a three-part "ImageTitleCaption" example), i.e. arguing binary is
    incidental.
  - line 9771 (verified verbatim): the author's own reply is genuinely
    mixed, not a clean acceptance of the n-ary reframing: "Struct = 最小の
    表現構造 これはニュアンスがちょっと違うな。**2項で構成される構造**
    というのが正解なんだけど、さらにいうと**関係性のある構造の最小単位**
    だからかな？" — the author affirms binary composition as "correct"
    while simultaneously speculating that the deeper reason might be
    relationality. This is not a resolution; it is the author holding both
    framings at once.
  - lines ~14256–14294 (verified verbatim): later, correcting a fabricated
    history draft (see §9), the author states the origin idea in his own
    words as "Fieldという視覚領域と**Structという二項の関係構造**が核とな
    っている" — again pairing "二項" and "関係構造" together, not choosing
    one over the other.

**Caution on the background agent's report**: the agent's own summary
characterized this as "RESOLVED toward relational... binary is incidental,"
citing the same lines quoted above. Direct re-reading of those exact lines
does not support that conclusion — the author's own words consistently
pair "binary" and "relational" rather than replacing one with the other.
The correct audit finding is that **this is a recurring, never-closed
tension**, present identically in the raw conversation, both history
reconstructions, and the current specification. It is not resolved by any
source examined. This is carried forward as the primary open question for
the Phase 2 Struct review, not pre-decided here.

### 3. Terminology that changed over time

Cross-referencing `dam_docs/history/*.md` and `dam_docs/chat(1).md`:

- Prime/Affix naming lineage: Meaning Unit → Semantic Node → Pair →
  Subject/Object/Associate → Prime/Qualifier → (chat only, ~line 4185–4229)
  Prime/Adjunct → Prime/Affix. `Adjunct` and `Qualifier` are real,
  seriously-considered rivals to `Affix` that appear in the raw chat but
  are absent from all three history documents — the history documents
  compress the naming search more than the transcript shows actually
  happened.
- A top-level concept called **Space** was proposed and provisionally
  adopted mid-conversation (chat lines ~8390–8420, verified verbatim):
  "Space └── Field └── Content └── Stack └── Struct," described as
  "全体の表現空間." `DAM_Design_History_Draft.md`'s own "Current open
  questions" section still lists "Final top-level terminology (Space /
  Section hierarchy)" as unresolved. Space does not appear anywhere in
  `dam_docs/docs/specification.md`, `pattern-library.md`, `roadmap.md`, or
  `ai-mapping.md`, nor in `DAM_Design_History_v2.md` or `v3.md`. No source
  examined contains an explicit rejection of Space — it appears to have
  been dropped by disuse between this conversation and the later history
  drafts, not by a recorded decision.
- **Field** was proposed at least twice in the transcript as "認知構造"/
  "認知される領域" (a cognitive construct/area) — once alongside the Space
  hierarchy (line ~8394) and once later (line ~9765, "Field = 認知構造") —
  before both history v2 and v3 independently record the same reversion:
  "認知科学から導いた概念ではありません... 視覚デザインを適用する範囲."
  This is one of the few terminology changes that is well-documented across
  all sources (chat, v2, v3, and current spec.md agree).
- **Content** zigzagged: proposed as a required tier ("Content = 意味を持
  つ内容," chat ~8390; "Field └ Content └ Struct," v2 lines 197–212) →
  questioned → currently demoted to "an implementation wrapper, not a
  mandatory DAM concept" (v2 lines 105–111; pattern-library.md §4.4). The
  demotion is consistent across history and current pattern-library, but
  **specification.md's vocabulary section never mentions Content at all**
  — the rejection is recorded only as an aside in an anti-patterns list,
  not as a stated modeling decision (see §10).
- A **Header** tier appears repeatedly in the transcript's tree diagrams
  (e.g. lines ~10156–10190) but is never formalized; the current model
  treats a header as an ordinary Struct instance (`header.struct` in
  specification.md's example), not a distinct DAM concept. This resolution
  is implicit — no source states "Header is not a tier, it is a Struct
  instance" as a decision.

### 4. Assumptions embedded only in examples

- Prime/Affix role reversal is asserted only through the Subtitle-Title
  pattern's note in `pattern-library.md` §1.3 ("Prime / Affix は文脈により
  入れ替わります") — `specification.md` never states role-reversibility as
  a general property of the Prime/Affix relation.
- Nested Struct composition (an Affix that itself contains a Prime/Affix
  Struct) exists as a worked example in the raw chat only
  (`chat(1).md` ~lines 9387–9399 and ~4487–4491, "Affix はさらに Struct を
  持つことができる"). It appears in neither `specification.md` nor
  `pattern-library.md`. If nesting is intended to be a modeling capability,
  it currently exists nowhere citable except the raw transcript.
- The Product-Price pattern (`pattern-library.md` §1.9) contains a
  self-aware caveat — "数値と単位は Struct として扱うか慎重に判断します" —
  that is itself an unresolved boundary case stated inline as a note,
  rather than being lifted out into the specification's open-questions
  list or tested as a worked boundary case per Phase 3's template.

### 5. Implementation-specific rules presented as abstract-model rules

`specification.md`'s "基本語彙" section, which is supposed to define the
abstract vocabulary, embeds concrete implementation detail directly inside
the Struct/Prime/Affix/Ornament definitions themselves: literal CSS class
names (`.struct`, `.prime`, `.affix`), an SCSS mixin call
(`@include dam-struct(...)`), and an HTML `<meta>` tag convention. The
work order explicitly warns that "DAM should not absorb a responsibility
merely because HTML/CSS can express it" — here the reverse has partly
happened: the HTML/CSS projection is written inline with the abstract
definition, with only a following prose sentence ("これは実装例であり、
DAM の概念そのものではありません") to separate them. The separation exists
in intent but not in document structure.

### 6. Unresolved questions already visible in the corpus

Explicitly stated, not inferred:

- `specification.md`, "保留事項" (5 items): Struct 二項/関係 fixation
  (see §2); Stack's internal representation; the Section/Field boundary;
  whether DAM classes are written directly in HTML or declared via
  SCSS/YAML; an AI-inferable internal representation.
- `DAM_Design_History_Draft.md`, "Current open questions" (5 items):
  top-level terminology (Space/Section — see §3, never revisited); formal
  Struct definition; formal Stack definition; representation of
  relationships in an internal model; metadata format for DAM-enabled
  documents.
- `DAM_Design_History_v2.md` and `v3.md`, "未解決"/no equivalent heading in
  v3 but same content: Struct's strict definition; Stack's formal
  definition; Section/Space organization; Field's responsibility; formal
  representation as a relation model; an AI-friendly internal
  representation.
- `perceptual-scale-hypothesis.md` (explicitly and correctly labeled
  "Status: exploratory / hypothesis," not folded into specification.md):
  7 open items about whether visual angle/viewport-relative sizing should
  become part of DAM's dimension model at all. This file is a good example
  of a hypothesis that has *not* been allowed to silently become normative
  — worth preserving as a positive pattern, not just auditing for
  problems.

### 7. Concepts whose responsibility overlaps another concept

- **Ornament vs. accessibility**: the raw chat (verified,
  `chat(1).md` ~line 12933 region) defines Ornament by semantic emptiness
  ("意味を持たない、または本文情報ではない視覚装飾"), with `aria-hidden`
  presented as one HTML consequence of that definition. `specification.md`
  and `ai-mapping.md` both list `aria-hidden`/`aside` alongside the
  definition in a way that reads as though the accessibility attribute
  were part of what makes something an Ornament, rather than a downstream
  implementation fact. The Phase 2 work order question ("is Ornament a DAM
  structural concept, a semantic-exclusion role, or a projection/
  accessibility concern?") is therefore live in the documents, not just
  hypothetically.
- **Section vs. Field**: the raw chat (~lines 12311–12451) reaches a
  fairly crisp separation — Section divides context/background at the
  document level, Field is "how to present content" within a Section, and
  multiple Fields per Section are explicitly fine. `specification.md`
  states a similar but thinner distinction and then re-lists "Section と
  Field の境界" as unresolved in its own pending-items section. The
  clearer articulation reached in conversation was not fully carried into
  the specification prose.

### 8. Examples the current model cannot classify cleanly

- **Section has zero worked examples** anywhere in `pattern-library.md`.
  Field, Struct, and Stack each have a dedicated pattern set; Section, one
  of the seven core vocabulary items, has none. This is a straightforward
  evidentiary gap, not a resolved absence.
- The Pattern Record Template in `pattern-library.md` §5 (Type, Structure,
  Examples, HTML Mapping, Site Base CSS Mapping, Variations, Notes) does
  not include fields for **counterexamples, non-responsibility, invariants,
  or completion status** — four of the twelve fields the work order
  requires per concept in Phase 3. Every existing pattern entry is
  therefore currently untested against counterexamples by construction of
  the template itself, not because counterexamples were checked and found
  absent.
- Anti-pattern §4.3 ("title-description の乱立") and §4.4 ("wrapper の過
  剰化") are the closest things to counterexamples in the current corpus,
  but they are framed as implementation anti-patterns (things not to write
  in HTML/CSS), not as model-boundary counterexamples (things that are not
  a Struct, or not a Field, and why).

### 9. Rejected or superseded ideas that should remain historically visible

- **Space** (top-level concept) — proposed and provisionally adopted, then
  dropped without a recorded reason (§3).
- **Qualifier** and **Adjunct** (Affix rivals) — seriously discussed in the
  raw chat, absent from all three history reconstructions, dropped without
  recorded rationale beyond author preference at the moment of choice (§3).
- **Header** as a distinct DAM tier — appears in diagrams, never formalized,
  implicitly resolved to "just a Struct" (§3).
- **`DAM_Design_History_v2.md` itself** is a case of a rejected artifact
  that was, until this audit, sitting in a local working copy with no flag
  distinguishing it from a trustworthy account. The author's own
  contemporaneous judgment (chat(1).md ~line 14256, quoted in §2/§10) was
  that v2 was "なかなか創作してるね" (fabricated/invented) relative to the
  actual origin story, prompting a requested redo that produced v3. This
  repository had never recorded that reliability judgment anywhere before
  this audit; it is now recorded in `dam_docs/history/README.md`.
- The CSS API's shift from an element-scoped mixin style (chat, ~line
  13687 region, described as changing alongside the Node→Relation shift)
  to the current relation-scoped mixin
  (`@include dam-struct($prime: ..., $affix: ...)` in `specification.md`)
  is a real, load-bearing design change that is not narrated anywhere —
  the current spec reflects the *result* of this shift without any source
  explaining that a shift happened.

### 10. Source material whose intended authority cannot be determined

- All of `dam_docs/` lacks PDM metadata; nothing marks any file as
  draft/active/superseded in a machine-checkable way (addressed
  structurally in §0 and Outcomes/Canonicalization).
- `dam_docs/chat(1).md` sat, prior to this audit, directly alongside
  `specification.md` with no marker distinguishing "raw source" from
  "reconstructed specification" — a reader unfamiliar with its origin could
  not tell the two apart by location alone.
- `DAM_Design_History_v2.md`'s authority is self-contradicted within the
  source material itself (§9) — it was retained verbatim (correctly, per
  "preserve before interpret") but had never been flagged as
  lower-reliability until this audit.
- `presentation-projection-handoff.md` asserts that "the machine-readable
  producer contract is owned by the BMI repository:
  `Period-Labs/Business-Model-Insight/definitions/presentation-projection.schema.json`."
  This audit did not independently verify that schema's current existence,
  version, or content against the live `Business-Model-Insight` repository;
  DAM's stated input boundary with BMI/WRI is taken on faith from this one
  file and has not been cross-checked. This is out of scope for DAM's own
  model completion but is recorded as an unverified external dependency.
- Content's rejection as a core concept (§3, §10) is asserted with
  confidence in `pattern-library.md`'s anti-patterns section but is absent
  from `specification.md`'s vocabulary section — meaning the one place a
  reader would look for "what is and isn't a DAM concept" does not actually
  say Content isn't one.

## Outcomes

| # | Issue | Disposition | Reason / next step |
|---|---|---|---|
| 0 | Legacy material placement (`dam_docs/`, `dam_docs/history/`, `chat(1).md`) | **Accepted** | Keep in place, unmoved; disposition made explicit in-repo and here (see Canonicalization). Full PDM "conform" restructuring deferred — not required for model completion. |
| 2 | Struct binary vs. relational | **Unresolved — carried forward** | Genuinely open across every source layer; not pre-decided by this audit. Feeds Phase 2 Struct review. |
| 3a | "Space" top-level concept | **Superseded (by disuse)** | No recorded rejection reason exists in any source; recorded here as a gap rather than invented. Retained as historically visible per this document; not reintroduced without new evidence. |
| 3b | "Qualifier" / "Adjunct" naming candidates | **Superseded** | Displaced by "Affix" at author's stated preference in the raw chat; no further action needed beyond historical visibility (recorded here). |
| 3c | "Header" as a DAM tier | **Rejected (implicit)** | Treated as an ordinary Struct instance. Recommend Phase 5 state this explicitly rather than leaving it implicit. |
| 3d | Content as a core DAM concept | **Rejected — but under-canonicalized** | Consistently rejected across history and pattern-library, but never stated in `specification.md`'s vocabulary section. Phase 5 MUST state this explicitly in the canonical specification (see Canonicalization). |
| 4a | Prime/Affix role reversal | **Accepted as real, currently under-stated** | Evidenced by pattern-library §1.3; needs to become a general stated property, not just an example footnote. Feeds Phase 2 Prime/Affix review. |
| 4b | Nested Struct (Affix containing a Struct) | **Deferred** | Real capability evidenced only in raw chat; not yet in specification.md or pattern-library.md. Feeds Phase 2 Struct review and Phase 3 boundary cases. |
| 5 | Implementation detail embedded in abstract vocabulary section | **Deferred to Phase 5** | Must be structurally separated (abstract definition vs. projection example) when the canonical specification is (re)written. |
| 7a | Ornament vs. accessibility overlap | **Deferred to Phase 2** | Raw chat's semantic-emptiness framing is more precise than current docs; needs to become the stated definition, with aria-hidden as a consequence, not a defining trait. |
| 7b | Section/Field boundary articulation | **Deferred to Phase 2** | Raw chat's articulation ("divides context" vs. "how content is presented") is clearer than current spec prose; adopt language, but the boundary itself still needs Phase 2 testing against counterexamples. |
| 8a | Section has no worked patterns | **Deferred to Phase 3** | Required work item: produce Section examples/counterexamples. |
| 8b | Pattern Record Template missing 4 of 12 required fields | **Accepted for revision** | Template will be extended in Phase 3 to include Non-responsibility, Invariants, Counterexamples, Completion status. |
| 9 | v2 reliability | **Accepted** | Flag recorded in `dam_docs/history/README.md`, effective immediately. |
| 9 | CSS API shift (element-scoped → relation-scoped) undocumented | **Accepted, informational** | No action required beyond recording it here; current spec already reflects the later, presumably correct state. |
| 10 | BMI schema dependency unverified | **Deferred, out of scope** | Not part of DAM model completion; recorded as an unverified assumption DAM currently relies on. |

## Canonicalization

Most outcomes above are explicitly **not** canonicalized yet — they are
carried forward into Phase 2 (core model review) and Phase 3
(examples/counterexamples) of the model-completion work order, where they
will be tested and, if accepted, written into the Phase 5 canonical DAM
specification with a link back to this document.

Two outcomes are canonicalized now, because they are documentation-
management decisions rather than DAM model decisions, and further delay
would leave the repository in an ambiguous state during the rest of this
work order:

1. **Legacy material disposition (Outcome #0)**: implemented directly in
   this commit as `dam_docs/README.md` and `dam_docs/history/README.md`
   updates. `dam_docs/` (all of it) is retained, unmoved, and explicitly
   marked non-canonical/evidentiary. `dam_docs/chat(1).md` and
   `dam_docs/history/*.md` are citable from this and future Design
   Dialogues by path and line number; they are not themselves Design
   Dialogues or specifications. The future canonical DAM specification
   (Phase 5) will be a new document under this repository's `docs/` tree,
   not a rename of anything under `dam_docs/`.
2. **v2 reliability flag (part of Outcome #9)**: implemented directly in
   this commit as a note in `dam_docs/history/README.md`.

All other outcomes remain pending canonicalization. This document will be
referenced (`related_to` / `informs`, once the target documents exist and
are registered PDM Documents with IDs) from the Phase 2 concept-level
Design Dialogues and from the eventual canonical specification.

## Preliminary PDM feedback (informational, expanded further in a later record)

The `design.dialogue` mechanism handled this audit well for one purpose it
was explicitly designed to test: separating "what was explored" from "what
is accepted," which prevented this audit from either (a) copying raw chat
claims straight into a specification, or (b) treating the background
agent's synthesis as ground truth without re-reading the cited source. The
requirement to distinguish proposal/review/contradiction/open-question as
reasoning roles within one document (rather than as separate types) was
sufficient for an audit of this shape; no need for independent lifecycle
was found in Phase 1. Whether that holds for the more granular Phase 2
concept-level dialogues is deferred to a later feedback update, per the
work order's request for a PDM feedback record at completion.
