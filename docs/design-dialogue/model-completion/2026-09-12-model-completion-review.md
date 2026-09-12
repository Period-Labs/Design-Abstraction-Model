---
pdm_version: "0.1"
id: dam-model-completion-review-2026-09-12
name: DAM Model Completion — Independent Review
slug: dam-model-completion-review-2026-09-12
type: design.dialogue
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: related_to
    target: dam-core-spec
  - type: related_to
    target: dam-model-completion-unresolved-questions
  - type: related_to
    target: dam-model-completion-pdm-feedback
---

# DAM Model Completion — Independent Review

## Context

The first DAM model-completion cycle produced a canonical specification, a revised Pattern Library, concept-scoped Design Dialogues, an unresolved-questions record, and feedback on PDM `design.dialogue`.

This review asks whether the result is sufficiently stable to call the abstract model complete, and whether the remaining issues are merely bounded uncertainty or expose weaknesses in the current core definitions.

## Question

Is the current DAM core model complete enough to freeze, or does it require another model-level validation cycle before downstream Analyzer/Linter/Compiler work should treat its vocabulary and invariants as stable?

## Exploration

### Finding 1 — the separation of source, dialogue and canonical specification works

The repository now distinguishes:

`raw/legacy source -> reconstructed Design Dialogue -> accepted outcome -> canonical specification`

This is a substantial improvement over the legacy state. Rejected and unresolved alternatives remain visible without becoming normative, and the canonical specification can be read independently of the raw conversation.

**Disposition: accepted.** This part of the completion process is sound.

### Finding 2 — Struct's current "stands-alone test" is useful but too strong as a definition-level invariant

The current core specification states that the Affix "does not stand alone as independently meaningful content without the Prime; the Prime does stand alone."

This works well for image/caption, product/price and content/CTA examples, but it is not robust enough to serve as a universal invariant.

Examples:

- a description may be a grammatical and meaningful sentence when isolated, while still functioning as an Affix to a title;
- an answer may be understandable in isolation in many question/answer pairs, while still functioning relationally as the answer to that question;
- a subtitle or alternate-language title may be independently meaningful even when the composition clearly treats one expression as attached to another;
- the existing Japanese-title / English-title unresolved case already exposes this weakness directly.

The more defensible invariant appears to be **asymmetric contextual/reference dependence**, not literal inability to stand alone as meaningful content.

The "stands-alone test" should therefore be retained as a strong heuristic/evidence test, but not frozen as the sole definition-level criterion until tested against a broader corpus.

**Disposition: reopen the Prime/Affix criterion in Cycle 2.**

### Finding 3 — the co-equal triad does not yet justify an n-ary Struct extension

The current unresolved record treats a co-equal triad as pressure against binary Struct.

That is premature. A triad may simply be:

- a composition/group with no Struct relation among its members;
- a Stack if the members are role-equivalent;
- a Field-contained group whose internal relation is outside current DAM scope;
- evidence for a missing composition concept, rather than evidence that Struct itself should become n-ary.

Before changing Struct cardinality, Cycle 2 should attempt to falsify these alternatives with observed examples.

**Disposition: keep Struct binary for now; test whether the apparent failure belongs to Struct or to an unmodeled composition/grouping layer.**

### Finding 4 — Section has not yet received independent empirical support

The Section/Field dialogue required a positive worked example and Phase 3 then created a "Company Section with text Field + full-bleed Map Field" example.

That demonstrates conceptual possibility, but it is not independent evidence if the example was constructed specifically to satisfy the model. The original problem remains: the corpus contained no naturally occurring worked Section example.

A generated example can test internal coherence, but cannot by itself establish that Section is a recurring abstraction worth retaining as first-class vocabulary.

**Disposition: Section remains provisional. Cycle 2 must use independently collected real examples across multiple targets before freezing it.**

### Finding 5 — Field remains partly projection-shaped

Field is defined as "a bounded scope within which a consistent set of visual-presentation rules is applied."

This is much cleaner than the legacy list of background/spacing/width properties, but "presentation rules" still describes the downstream styling/projection mechanism more than the abstract design structure itself.

Cycle 2 should test whether Field is fundamentally:

- a scope of shared visual treatment;
- a perceptual grouping/region;
- a composition context;
- or a target-independent scope that can later project to styling rules.

The earlier history around "recognition/perceptual region" should not be re-adopted automatically, but it remains relevant evidence that the abstraction boundary is not yet fully settled.

**Disposition: reopen Field's target-independent definition, without discarding the current rule-scope interpretation.**

### Finding 6 — Ornament's authority boundary needs one more distinction

The current specification defines Ornament as excluded from the meaning-bearing content graph, while the cross-layer model says semantic meaning is owned upstream of DAM.

Those statements can coexist only if DAM is classifying an already-provided semantic/content intent, not independently deciding whether something has meaning.

Cycle 2 should state explicitly whether Ornament is:

- producer-declared;
- inferred from evidence with uncertainty;
- or a DAM-authored semantic exclusion decision.

The third option would conflict with the stated upstream semantic-meaning boundary.

**Disposition: clarify Ornament as a classification over upstream intent, with inference allowed but never silently authoritative when intent is ambiguous.**

### Finding 7 — unresolved tooling thresholds are not model blockers

Confidence thresholds, human-review routing, and the unverified BMI live schema are downstream implementation/integration concerns. They do not prevent the abstract model from becoming complete.

**Disposition: keep outside model-completion blocking criteria.**

### Finding 8 — PDM `design.dialogue` passed its primary test, but its ecosystem surfaced two gaps

The DAM exercise supports the current choice to keep Proposal, Review, Contradiction and Open Question as reasoning roles rather than separate DocumentTypes.

Two adjacent PDM needs emerged:

1. a maintained non-normative evidence/example corpus has no proper DocumentType;
2. `provisional.unknown` relation restrictions make source-direction semantics awkward.

These are PDM follow-up items, not failures of `design.dialogue` itself.

**Disposition: keep `design.dialogue` provisional until these feedback items are recorded/handled, then it is a candidate for stable. No second project is strictly required by the current PDM promotion rule, but another materially different use would improve confidence.**

## Outcomes

The first cycle is accepted as a successful **model-completion pass**, but the DAM core model should not yet be frozen as complete.

Cycle 2 should be narrow and falsification-oriented. It should not repeat the repository audit or rewrite all documents. It should challenge four model-level points:

1. Prime/Affix dependency criterion;
2. binary Struct vs. generic composition/grouping pressure;
3. Field/Section abstraction boundary using independent observed examples;
4. Ornament's authority relationship to upstream semantic intent.

All other unresolved items remain non-blocking unless Cycle 2 evidence connects them to one of these four points.

## Canonicalization

No canonical DAM specification change is made by this review itself.

A second-cycle Design Dialogue may supersede or refine current definitions only after evidence is gathered and alternatives are tested. Until then, `docs/design-abstraction-model-spec.md` remains the active canonical specification with the caveats recorded here.
