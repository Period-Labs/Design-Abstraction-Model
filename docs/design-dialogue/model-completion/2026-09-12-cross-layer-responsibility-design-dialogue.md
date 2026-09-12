---
pdm_version: "0.1"
id: dam-cross-layer-responsibility
name: DAM Cross-Layer Responsibility Model
slug: dam-cross-layer-responsibility
type: design.dialogue
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: informed_by
    target: dam-struct-definition
  - type: informed_by
    target: dam-stack-definition
  - type: informed_by
    target: dam-section-field-boundary
  - type: informed_by
    target: dam-ornament-definition
  - type: informed_by
    target: dam-model-completion-repository-audit
    evidence: "Uses audit finding §5 (implementation detail embedded inside abstract vocabulary text) as the concrete violation this dialogue must correct."
---

# DAM Cross-Layer Responsibility Model

Phase 2 of the model-completion work order, closing item: make explicit
which layer owns semantic meaning, design relation, composition/grouping,
layout, visual styling, and implementation mapping, so that DAM does not
absorb a responsibility merely because HTML/CSS happens to be able to
express it. This document synthesizes the four concept-level reviews above
rather than re-deriving them.

## Context

The repository audit (§5) found that `specification.md` embeds concrete
CSS/HTML detail (class names, an SCSS mixin call, a `<meta>` tag
convention) directly inside the prose defining Struct/Prime/Affix/
Ornament, with only a following sentence disclaiming that the example is
"not the concept itself." `presentation-projection-handoff.md` already
establishes, for one concrete pipeline (BMI/WRI → DAM → renderer), that
content meaning and priority are produced upstream of DAM and that DAM
must not be handed layout/pixel-placement instructions by that producer.
This dialogue generalizes that boundary across all of DAM, using the
concept-level findings already reached in the four preceding reviews.

## Question

For each of: semantic meaning, design relation, composition/grouping,
layout, visual styling, and implementation mapping — which layer owns it,
and where does the current documentation blur that ownership?

## Exploration

### Proposal — a six-layer ownership model, derived from the concept reviews already completed

1. **Semantic meaning** — owned upstream of DAM, by whatever produces the
   content (a document author, a CMS, or an explicit producer contract
   such as BMI/WRI's Presentation Projection). DAM receives already-
   meaningful content blocks; it does not decide what they mean.
   Evidence: `presentation-projection-handoff.md` states this explicitly
   for the BMI/DAM boundary ("BMI/WRI determines what should be
   communicated... DAM determines how that meaning is visually
   expressed"); nothing in the Struct/Stack/Ornament reviews contradicts
   generalizing it.

2. **Design relation** — DAM's own core, proprietary layer: Struct
   (asymmetric Prime/Affix attachment, per the Struct review), Stack
   (positional/role equivalence among collection members, per the Stack
   review), and Ornament (semantic-exclusion classification, per the
   Ornament review). This is the layer DAM exists to own and the layer
   least represented in HTML/CSS today — it is DAM's actual contribution.

3. **Composition / grouping / scope** — Field (a bounded scope for
   applying a consistent set of presentation rules) and, conditionally,
   Section (an outer document-level grouping, per the Section/Field
   review's still-unproven hypothesis). This layer decides which Structs/
   Stacks/Ornaments share a visual-treatment scope; it does not decide the
   scope's visual arrangement.

4. **Layout** — grid vs. list vs. carousel, direction, wrapping, and
   geometry/positioning. The Stack review already established that
   arrangement is a projection of the Stack relation, not part of Stack's
   own definition. Layout is therefore **not** owned by DAM's core model
   (layers 2–3); it is decided when a Field/Stack is projected to a
   specific target (HTML/CSS grid, a slide layout, a print grid).

5. **Visual styling** — color, shadow, typography, motion, concrete
   spacing values. `specification.md`'s own CSS layer stack already places
   this at Site Base CSS / Site Decoration CSS, below the DAM class API.
   Consistent with the Prime/Affix review's finding that visual weight
   (e.g. which element is bolded/colored) is an unreliable signal for
   DAM-level roles — visual styling is real, but it is downstream of, and
   must not be confused with, DAM's design-relation layer.

6. **Implementation mapping** — concrete HTML tags, ARIA attributes, CSS
   classes/mixins, or non-web target representations (PPTX shapes, print
   layout primitives). `ai-mapping.md`'s own "Step 6/7" and
   `presentation-projection-handoff.md`'s "target-specific renderer" both
   already treat this as a distinct final step, separate from DAM relation
   inference.

Cross-cutting, not a seventh layer: **confidence/uncertainty**.
`ai-mapping.md` already attaches confidence scores to inferred Struct/
Prime-Affix/HTML-mapping outputs. This is a property attached to an
inference result at any of layers 2, 3, or 6 when that result was produced
by inference rather than explicit authoring — not an additional ownership
layer of its own. Recorded here for Phase 5 to carry forward, not resolved
further in this pass.

**Outcome: accepted** as the working ownership model. It does not
introduce new concepts; it organizes conclusions already reached in the
four concept reviews plus the existing BMI/DAM boundary document.

### Concrete correction required — separate definition from projection in document structure, not just in a disclaimer sentence

The audit's §5 finding is a structural/document problem, not just a
conceptual one: mixing a layer-4/5/6 example inline with a layer-2
definition, even with a disclaimer sentence, has already produced
measurable confusion (the Ornament/`aria-hidden` and Prime/visual-strength
issues found in the two concept reviews above are exactly the kind of
drift this causes — an implementation consequence read back into the
abstract definition).

**Outcome: accepted.** The Phase 5 canonical specification MUST present,
for each concept, its layer-2/3 definition and non-responsibility as
self-contained prose, with any layer-4/5/6 example (HTML, CSS, SCSS,
`<meta>` conventions) placed in a clearly separated "Projection example"
subsection that cannot be mistaken for the definition itself. This is a
direct, testable authoring constraint for Phase 5, not merely a
restated principle.

## Outcomes

| Item | Disposition |
|---|---|
| Six-layer ownership model (semantic meaning / design relation / composition-scope / layout / visual styling / implementation mapping) | Accepted, synthesized from prior reviews |
| Confidence/uncertainty as a cross-cutting property, not a seventh layer | Accepted, carried to Phase 5 |
| Definition/projection separation as a structural (not just conceptual) requirement | Accepted, stated as an authoring constraint for Phase 5 |

## Canonicalization

Pending Phase 5. The six-layer model becomes the organizing structure of
the canonical specification's "Cross-layer model" section, and the
definition/projection separation constraint governs how every concept
section (Section, Field, Struct, Prime, Affix, Stack, Ornament) is
authored. Not yet written into any canonical document.
