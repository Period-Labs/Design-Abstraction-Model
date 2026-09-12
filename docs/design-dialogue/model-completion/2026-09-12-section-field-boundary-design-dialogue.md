---
pdm_version: "0.1"
id: dam-section-field-boundary
name: DAM Section/Field Boundary Review
slug: dam-section-field-boundary
type: design.dialogue
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: informed_by
    target: dam-model-completion-repository-audit
    evidence: "Uses the repository-audit finding (§7, §8) that Section has zero worked patterns and that the raw chat's Section/Field articulation is clearer than the current spec prose."
  - type: related_to
    target: dam-pattern-library
    evidence: "Amended below after Phase 3 produced a worked multi-Field-per-Section example."
---

# DAM Section/Field Boundary Review

Phase 2 of the model-completion work order. Scope: Section, Field, and the
boundary between them.

## Context

`specification.md` defines Section as a document/semantic-level division
that may carry section-wide background/whitespace, and Field as a visual
scope nested inside a Section where presentation rules (background,
whitespace, decoration, content width) apply; Struct/Stack/Ornament are
placed inside Fields. The specification's own pending-items list still
lists "Section と Field の境界" (the Section/Field boundary) as unresolved.

`pattern-library.md` §3 provides six Field patterns: Hero Field, Feature
Field, Product Field, Company Field, CTA Field, Footer Field. **It
provides zero Section patterns.** `DAM_Design_History_v2.md` (lines
176–193) records that deleting Section from the model was proposed and
discussed, then rejected in favor of co-existence, without a worked example
ever being produced to demonstrate what Section adds once rejected.

## Question

Does Section belong to DAM itself, or is it a semantic/document projection,
or merely a useful mapping concept? What is Field's actual defining
property — is it background/spacing/width/decoration/visual grouping
themselves, or something those are consequences of? Where exactly is the
boundary?

## Exploration

### Finding — Field's named patterns occupy exactly the granularity Section is defined to own

Hero, Feature, Product, Company, CTA, and Footer are, in ordinary web
practice, what most people call "sections" of a page — each is a
document-level, semantically distinct division, which is precisely
`specification.md`'s own definition of Section ("文書上・意味上の大きな区
切り"). Yet every one of these is filed as a **Field** pattern, and no
Section pattern exists anywhere in the corpus.

This is not merely an evidentiary gap (as noted in the repository audit,
§8) — it raises a substantive question of whether Section is doing any
independent work in the model as currently used, or whether Field has
absorbed Section's practical role while Section remains a theoretically
stated but practically untested concept. `DAM_Design_History_v2.md`'s
record of a "delete Section" proposal being raised and only discursively
rejected (never tested against a positive example) is consistent with this
being a real, unresolved weakness rather than a settled matter.

### Proposal — Section and Field are both real, but their boundary is only observable when they diverge; the corpus has never shown a case where they diverge

The raw chat reaches a workable distinction (`chat(1).md` ~lines
12317–12451, per background review, not independently re-verified line by
line in this pass but consistent with `specification.md` and both history
files): Section divides context at the document level, primarily through
things like background/margin that span an entire content area; Field is
the scope within which presentation of the content is designed; **a
Section may contain more than one Field.**

If that is correct, Section and Field only become *visibly* distinct when
a single Section contains multiple, differently-treated Fields — e.g. one
shared-background band of a page containing two side-by-side areas with
different internal spacing/decoration rules (two Fields, one Section). In
the common case where a page's semantic division and its visual-treatment
scope coincide 1:1 (one Hero area = one background = one set of spacing
rules), Section and Field boundaries are identical, and only one wrapping
level is observable — which is exactly the situation reflected in every
existing Field pattern.

**This proposal is only partially testable from current evidence.** No
example in `pattern-library.md`, `specification.md`, the history files, or
(per the background review) the raw chat shows a worked case of one
Section containing multiple materially-distinct Fields. The boundary
therefore currently rests on a plausible but unproven hypothesis.

**Outcome: accepted as the working hypothesis, explicitly flagged as
unproven.** Section = an optional outer grouping, used only when a
document-level context boundary (typically background/whitespace) does not
coincide 1:1 with a single Field's visual-treatment scope; Field = the
scope within which a consistent set of presentation rules apply,
nestable inside a Section. Section is not deleted, but its status is
downgraded from "defined and demonstrated" to "defined and awaiting a
positive worked example" — Phase 3 MUST produce at least one genuine
multi-Field-per-Section example, or this hypothesis should be reconsidered
in favor of merging Section into Field.

### Field's defining property vs. its common consequences

The work order asks whether background, spacing, width, decoration, and
visual grouping are consequences of Field or merely common projections.

Testing by removal: could something still usefully be called a Field with
none of background, decoration, or grouping cues present, if it still
constrained, say, only content width? `specification.md`'s own wording
already treats Field as "視覚デザインを適用する範囲を限定する" (an area
that *limits where* visual rules apply) — the scoping function, not any
one visual property, is the stated core. Background, spacing, width,
decoration, and visual grouping are the *typical things* a Field's scope
governs, not properties that must all be present for something to count as
a Field.

**Outcome: accepted.** Field's defining property is that it establishes a
bounded scope for applying a consistent set of visual-presentation rules.
Background/spacing/width/decoration/visual-grouping are consequences and
common projections of that scope, not the definition itself — parallel to
how an HTML tag is a projection of Struct, not Struct's definition.

## Outcomes

| Item | Disposition |
|---|---|
| Field's named patterns overlap Section's defined granularity | Confirmed finding, not previously stated this explicitly anywhere in the corpus |
| Section deletion (history proposal) | Not adopted, but re-opened as conditional — depends on Phase 3 producing a genuine multi-Field-per-Section example |
| Section = outer grouping used only when it doesn't coincide 1:1 with a single Field | Accepted as working hypothesis, explicitly unproven |
| Field's defining property = scope for consistent presentation rules | Accepted; background/spacing/width/decoration/grouping are consequences, not the definition |

## Canonicalization

Pending Phase 5, contingent on Phase 3 evidence. If Phase 3 produces a
genuine multi-Field Section example, Section is canonicalized as an
optional outer grouping per the hypothesis above. If Phase 3 cannot produce
one, this document's Outcome should be revisited before Phase 5, and
merging Section into Field (or demoting Section to a pure document/HTML
mapping convenience rather than a DAM-model concept) should be considered
as an alternative — not silently defaulted to keeping Section for
tradition's sake. Not yet written into any canonical document.

## Amendment (2026-09-12, Phase 3 update)

Phase 3 (`docs/design-abstraction-model-pattern-library.md`, Section and
Field entries) produced one worked example: a Company Section sharing a
single background band while containing two Fields with genuinely
different presentation-rule scopes (a text-content Field with standard
padding/width, and a full-bleed Map Field). This satisfies the condition
this document set for treating Section as demonstrated rather than purely
hypothetical.

**Outcome updated**: Section is retained as a first-class concept, upgraded
from "defined and awaiting a positive worked example" to "defined and
evidenced by one worked example." This is explicitly **not** treated as a
closed matter — one example is a low evidentiary bar relative to the rest
of the vocabulary, and the Pattern Library entry for Section records this
gap directly rather than treating it as fully resolved. Phase 5 should
still weigh whether further pattern-gathering strengthens or undermines
Section's independent justification before treating it as settled at the
same confidence level as Field.
