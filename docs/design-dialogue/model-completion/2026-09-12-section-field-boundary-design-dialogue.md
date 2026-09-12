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
    evidence: "Amended below after Phase 3 produced a worked multi-Field-per-Section example, later retracted."
  - type: related_to
    target: dam-model-completion-review-2026-09-12
    evidence: "Amended per Finding 4 and Cycle 2 Track C; retracts the Phase 3 example as non-empirical."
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

## Amendment (2026-09-12, Cycle 2 — Track C): the Phase 3 example is retracted as empirical support

The independent review (`2026-09-12-model-completion-review.md`,
Finding 4) correctly identified that the Phase 3 "Company Section + Map
Field" example was **constructed to satisfy the model**, not found in
independently existing evidence. Per `2026-09-12-cycle-2-work-order.md`'s
explicit rule, a constructed example "MUST NOT be counted as empirical
evidence that a vocabulary concept recurs in real design practice." The
Phase 3 upgrade above is therefore **retracted as empirical support**,
though the text is left in place (struck through in effect, not deleted)
so the retraction itself remains visible, per "history over overwrite."

Track C required searching for independently observed examples across
web/presentation/print showing: (a) one larger region containing multiple
independently treated visual scopes; (b) a visual scope without an obvious
semantic section; (c) semantic sections without distinct visual scopes.

### Search results (real, with provenance)

- **(c), confirmed**: Wikipedia articles (e.g.
  `https://en.wikipedia.org/wiki/Eiffel_Tower`) have clear document-
  semantic sections ("History," "Design," "Impact...") with **no
  corresponding distinct visual-treatment scope** — every section shares
  identical background, spacing, and typography. This is a real,
  universally verifiable example of semantic Section existing with no
  independent Field-level visual role.
- **(a), not found**: `https://www.starbucks.com` (fetched 2026-09-12) was
  checked directly and explicitly does **not** exhibit one shared
  background/region containing multiple differently-treated Fields; its
  promo blocks are "sequential blocks rather than unified sections with a
  single background containing two visually distinct sub-areas" (direct
  fetch result). A separate attempt to locate a real company "About
  us"/"Access" page combining a text block and an embedded map under one
  shared background (the same shape as the Phase 3 constructed example)
  did not surface a citable, independently verified instance; general
  web-design commentary confirms text+map "access" sections are a common
  Japanese corporate-site convention, but no single real page was
  independently confirmed to place them under one demonstrably shared
  visual scope with internally differing Field treatment, as opposed to
  simply being adjacent content in one ordinary Field.
- **(b), not tested**: no independently observed candidate was found or
  checked this cycle.

### Disposition

Two real, checked sources are consistent with the *opposite* of what
Section's justification needs: Wikipedia demonstrates that semantic
sections routinely carry no independent visual role at all, and Starbucks
demonstrates that a real, high-traffic commercial site does not use the
one-background/multiple-Field pattern Section's justification depends on.
No independently observed positive case (a) was found despite a genuine
search attempt across two rounds of queries and two direct page checks.

Per Track C's explicit outcome options, and given the constructed example
is no longer countable as evidence: **Section is demoted from "first-class
DAM concept, evidenced" to "projection/document-mapping convenience."**
Section is not deleted from the vocabulary — grouping Fields under a
shared document landmark (e.g. an HTML `<section>`) remains a legitimate,
useful thing to be able to say when mapping to a target — but it is no
longer asserted to carry independent DAM-model invariants distinct from
Field's. Its earlier "invariant" (a Section's boundary must be
demonstrable independently of any one Field's boundary) is withdrawn as
unevidenced.

This does not merge Section into Field outright (Track C's most
aggressive option) because the Wikipedia evidence shows the *reverse*
direction genuinely occurs (a Section-level document boundary with no
Field-level visual distinction) — that is still a real, useful thing to be
able to represent for document/HTML-mapping purposes, even though it
carries no additional DAM-relational content beyond "this groups these
Fields under one document landmark."

## Outcome (Cycle 2)

| Item | Disposition |
|---|---|
| Phase 3 Company-Section/Map-Field example as empirical support | **Retracted** — constructed, not observed, per reviewer finding |
| Search for a real one-background/multiple-Field example | Attempted, **not found** |
| Real confirmation of semantic-section-without-visual-scope | **Found** (Wikipedia) — supports demoting, not strengthening, Section's independent status |
| Real confirmation Starbucks lacks the pattern | **Found** — a second independent negative result |
| Section's status | Demoted from "first-class concept, evidenced" to "projection/document-mapping convenience, not independently DAM-relational" |

## Canonicalization (Cycle 2)

Incorporated into `docs/design-abstraction-model-spec.md`: Section's
entry is rewritten to state its demoted status and cite this amendment
and the retraction, rather than presenting the withdrawn Phase 3 example
as support.
