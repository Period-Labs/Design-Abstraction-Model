---
pdm_version: "0.1"
id: dam-model-completion-pdm-feedback
name: PDM design.dialogue Feedback — DAM Model Completion
slug: dam-model-completion-pdm-feedback
type: provisional.unknown
status: draft
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: related_to
    target: dam-model-completion-repository-audit
  - type: related_to
    target: dam-model-completion-review-2026-09-12
provisional:
  proposed_type: process-feedback
  reason: >-
    This is feedback about a PDM specification itself, produced as a
    deliverable of using that specification, not a design exploration
    about DAM and not a normative DAM document. No registered type fits
    "structured feedback on a Core/provisional type's fitness," which is
    itself worth reporting.
  discovered_by: dam-model-completion-work-order
  discovered_at: 2026-09-12
---

# PDM `design.dialogue` Feedback — DAM Model Completion

Required deliverable of the DAM model-completion work order, and the
"first intended validation project" referenced in
`Period-Labs/Project-Documentation-Model/spec/document-types/design-dialogue.md`'s
"Provisional stability and validation" section. This records what the
exercise actually found, not a general opinion about the spec.

## Was `design.dialogue` sufficient?

Yes, for everything the spec's validation section asked this project to
test:

- **Competing definitions of Struct/Prime/Affix/Stack/Field/Section**:
  preserved and tested across
  `2026-09-12-struct-definition-design-dialogue.md`,
  `2026-09-12-prime-affix-relational-definition-design-dialogue.md`,
  `2026-09-12-stack-definition-design-dialogue.md`, and
  `2026-09-12-section-field-boundary-design-dialogue.md`, each reaching an
  accepted disposition without erasing the losing alternative.
- **Contradictions and counterexamples**: the Prime/Affix visual-strength
  contradiction (spec text says Prime isn't about importance;
  `ai-mapping.md` used visual strength as an inference signal anyway) was
  identified, demonstrated against existing patterns, and resolved with a
  stated correction — a concrete example of the type doing its intended
  job.
- **Rejected/superseded terminology**: "Space," "Qualifier," "Adjunct," and
  "Header-as-tier" were traced through the repository audit and given an
  explicit disposition (superseded/rejected, with reasons recorded or
  explicitly noted as unrecorded) rather than being left to quietly
  disappear.
- **Intentionally unresolved boundaries**: consolidated in
  `2026-09-12-unresolved-questions.md`, each with a stated reason for
  remaining open and the evidence that would close it — the spec's
  "Canonicalization rule" (explicitly record pending canonicalization
  rather than resolve by default) was directly usable for this.
- **Extraction into canonical DAM specification**: `docs/design-
  abstraction-model-spec.md` links every normative statement back to the
  dialogue that produced it, and states unresolved items separately rather
  than papering over them.

No case was found in this exercise where Proposal, Review, Contradiction,
or Open Question needed independent lifecycle, identity, or cross-document
addressability beyond being a labeled subsection within a bounded
`design.dialogue` document. Treating them as reasoning roles rather than
DocumentTypes held up in practice, including in the one document
(`2026-09-12-struct-definition-design-dialogue.md`) that carried three
competing proposals with an internal review that partially rejected one of
them.

## What worked well, worth keeping

Splitting the work order's Phase 2 ("re-evaluate at minimum: Section,
Field, Struct, Prime/Affix, Stack, Ornament, cross-layer model") into five
sibling, concept-scoped `design.dialogue` documents rather than one large
document kept each bounded question genuinely bounded, and let a synthesis
document (the cross-layer dialogue) cite the concept-level ones by
`informed_by` without duplicating their content. This wasn't obvious in
advance from the spec text alone; a worked example of "one broad review
phase decomposed into several sibling dialogues" would be a useful
addition to the spec's guidance.

## Friction found, worth reporting

**`provisional.unknown`'s allowed relation kinds are directional in a way
that caused avoidable churn.** `registry/document-types.yml` permits
`provisional.unknown` documents to declare only `related_to`, `informs`,
and `depends_on` — not `informed_by` or `evidenced_by`. When
`docs/design-abstraction-model-pattern-library.md` (necessarily typed
`provisional.unknown`, see next finding) needed to cite the five concept
dialogues it drew evidence from, the natural relation was `informed_by`,
which is not in the allowed list. The workaround was `related_to`, which
is valid but loses the directionality that would have made the citation
more precise. The alternative — going back to edit five already-committed
`design.dialogue` files to add outbound `informs` edges pointing at a
document that didn't exist yet when they were written — is procedurally
correct but awkward in a fast-moving exploration where the citing document
is usually written after its sources. Recommend either widening
`provisional.unknown`'s allowed relations to include the inverse forms, or
adding explicit guidance on which side should declare a relation when the
citing document is newer.

**No registered type fits a deliberately-permanent, growing evidence
corpus.** The Pattern Library is not a `design.dialogue` (it isn't a
bounded question with proposals/outcomes) and not a `specification.core`
(it isn't normative). `provisional.unknown`'s own description ("preserves
a discovered document until classification is resolved," a 7-day review
cycle) frames it as a temporary holding state pending classification, not
a type a project intentionally keeps using indefinitely. Using it here
technically works but is a semantic mismatch — recommend PDM consider a
lightweight registered type for a maintained, non-normative
example/counterexample or evidence corpus that supports a
`specification.core` document without claiming its authority.

## Verdict

No new PDM DocumentType is required for Proposal, Review, Contradiction,
or Open Question based on this exercise — the spec's existing approach
(reasoning roles within one document) is sufficient. Two smaller,
concrete improvements are suggested above (relation-kind symmetry for
`provisional.unknown`; a possible lightweight evidence-corpus type) as
targeted refinements, not architectural changes.

## Addendum (2026-09-12, Cycle 2)

A second, independent review (`2026-09-12-model-completion-review.md`)
and a falsification-oriented Cycle 2
(`2026-09-12-cycle-2-work-order.md`) exercised `design.dialogue`'s update
mechanism directly, rather than its initial-authoring mechanism: four
already-`active` Cycle 1 dialogues (Struct, Prime/Affix, Section/Field,
Ornament) were revised via an `## Amendment (...)` section appended to
each, rather than superseded by new documents. This matches the spec's
own guidance that "completion of a design question does not require
archiving the dialogue" and that update is triggered by "a contradiction
with authoritative documentation is discovered" / "an outcome changes
disposition."

**This worked well and is worth confirming as the intended pattern**: it
kept each concept's full reasoning history (original proposals, the first
resolution, the reviewer's challenge, and the revised resolution) in one
place, in chronological order, rather than scattering a concept's history
across multiple documents or forcing a confusing rename/supersession of a
document that was never wrong in its own terms — it was reasonably
concluded, then genuinely falsified by better evidence later. One of the
four amendments (Section/Field) needed to **retract a prior finding
entirely** (a constructed example that had been miscounted as empirical
support) rather than merely add to it; the amendment pattern handled a full
retraction gracefully by leaving the original text in place with an
explicit correction, rather than requiring deletion or a new document.

No new friction was found beyond the two items already reported. This
addendum reinforces, rather than changes, the original verdict: no new
DocumentType is needed, and `design.dialogue`'s amendment-based update
path is a good fit for exactly the kind of "review challenges an
accepted outcome" cycle this project just went through.
