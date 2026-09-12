---
pdm_version: "0.1"
id: dam-core-spec
name: Design Abstraction Model — Core Specification
slug: dam-core-spec
type: specification.core
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: related_to
    target: dam-model-completion-repository-audit
  - type: related_to
    target: dam-struct-definition
  - type: related_to
    target: dam-prime-affix-relational-definition
  - type: related_to
    target: dam-stack-definition
  - type: related_to
    target: dam-section-field-boundary
  - type: related_to
    target: dam-ornament-definition
  - type: related_to
    target: dam-cross-layer-responsibility
  - type: related_to
    target: dam-pattern-library
---

# Design Abstraction Model — Core Specification

This is the canonical DAM specification produced by the Phase 5
model-completion pass. It supersedes `dam_docs/docs/specification.md` as
the authoritative statement of the model, but does not delete or rewrite
that file — `dam_docs/docs/specification.md` remains as retained legacy
evidence per
`docs/design-dialogue/model-completion/2026-09-12-repository-audit-design-dialogue.md`.

Every normative statement below traces to an accepted Outcome in one of
the Phase 2/3 Design Dialogues listed in this document's `relations`. Where
something remains genuinely unresolved, it is stated as unresolved here,
not silently decided — full detail is in
`docs/design-dialogue/model-completion/2026-09-12-unresolved-questions.md`.

## Purpose

DAM abstracts recurring design structures and relations that exist prior
to, and independently of, any single implementation projection (HTML/CSS,
print, presentation slides, native UI). It gives humans and AI a shared
vocabulary for design intent that survives translation across targets.

## Scope

In scope: the relational vocabulary (Section, Field, Struct, Prime, Affix,
Stack, Ornament), the invariants and distinctions that define them, the
responsibility boundary between DAM and its projections, and the criteria
for extending the model versus merely adding evidence to it.

Out of scope, by design (see "Non-responsibility" below): content
meaning/authorship, visual styling values, layout/arrangement mechanics,
and target-specific rendering.

## Requirements

### 1. Vocabulary

Each concept is stated as a definition first. Any HTML/CSS or other
implementation projection is given afterward, under "Projection example,"
and is illustrative only — it is never part of the definition.

#### Struct

**Definition.** An asymmetric two-role relation between a Prime and an
Affix. The Affix does not stand alone as independently meaningful content
without the Prime; the Prime does stand alone. Either role's content may
itself be a nested Struct, a Stack, or a group of elements.

**Projection example.** `<figure class="struct"><img class="prime">
<figcaption class="affix">…</figcaption></figure>`. The HTML tag choice
follows document semantics; it is not what makes something a Struct.

#### Prime / Affix

**Definition.** Prime and Affix are Struct's two roles. Role assignment is
determined by which side remains independently meaningful when isolated
(Prime) versus which side does not (Affix) — the **stands-alone test**.
Role assignment is per-instance and per-communicative-intent, not fixed by
content type or pattern name; the same content-type pairing (e.g. a
product name and a price) can take either assignment depending on what the
composition is actually communicating.

**Non-responsibility.** Visual weight (size, color, boldness) is not a
reliable signal of which side is Prime, and MUST NOT be used as a primary
inference criterion — the Product-Price and Content-CTA patterns
(`docs/design-abstraction-model-pattern-library.md`) are standing
counterexamples where the visually dominant element is Affix, not Prime.

#### Stack

**Definition.** A relation of positional/role equivalence among two or
more members of a collection. Members need not share content type or
shape; cardinality of exactly two is permitted (see CTA Stack in the
Pattern Library).

**Distinguishing Stack from Struct**, when a collection has exactly two
members: apply the stands-alone test to the two members against each
other. If both are independently meaningful, it is a Stack of
role-equivalent members. If one is dependent on the other, it is a Struct.

**Projection example.** List, grid, or carousel markup/arrangement — all
are projections of the same Stack relation; the arrangement choice is not
part of Stack's definition (see §3, Layout).

#### Field

**Definition.** A bounded scope within which a consistent set of
visual-presentation rules is applied. Background, spacing, width,
decoration, and visual grouping are consequences and common instances of
this scope, not the definition of it — a Field with none of those, but
with at least one presentation rule in force, still qualifies.

**Projection example.** A `div`/`section` element carrying a scoped class;
the tag choice is not definitional.

#### Section

**Definition.** An optional outer grouping used when a document-level
context boundary (typically a shared background or whitespace band) does
not coincide one-to-one with a single Field's presentation-rule scope. A
Section may contain one or more Fields. When a page's semantic division and
visual-treatment scope coincide 1:1 (the common case), Section and Field
boundaries coincide and only one wrapping level is materially observable —
this is expected, not an error.

**Evidentiary note.** Section currently rests on one worked example (a
shared-background area containing a standard-width text Field and a
full-bleed Map Field —
`docs/design-abstraction-model-pattern-library.md`). It is retained as a
first-class concept on that basis, but with lower confidence than the rest
of the vocabulary; see the unresolved-questions record.

**Projection example.** `<section>` where document semantics support it;
tag name alone does not establish DAM Section status.

#### Ornament

**Definition.** A classification marking an element as excluded from the
meaning-bearing content graph that Struct/Stack/Field organize. Ornament is
not a peer relational concept alongside Struct/Stack/Field — it is a prior
in/out classification applied before those relations are considered for an
element.

**Non-responsibility.** Accessibility markup (`aria-hidden`, etc.) is a
reliable consequence and inference signal of Ornament status, but is not
Ornament's definition.

**Projection example.** `aside`, `aria-hidden="true"`, or an equivalent
non-web signal (e.g. a "decorative" flag in a target renderer's object
model).

### 2. Invariants

- Every Struct instance has exactly one Prime and one Affix at a given
  level of composition; deeper structure is expressed by nesting a Struct,
  Stack, or group inside a role, not by adding a third role at the same
  level.
- An Affix's meaning is incomplete or referentially void in isolation from
  its Prime; a Prime's meaning is not.
- A Stack has at least two members occupying equivalent positions in a
  collection; content homogeneity across members is not required.
- A Field defines at least one presentation-rule scope.
- An Ornament carries no content-graph meaning and therefore has no
  Prime/Affix or Stack role.

### 3. Essential distinctions

- **Struct vs. proximity/grouping/layout**: co-location alone (two adjacent
  paragraphs with no dependency between them) is not Struct. Struct
  requires the asymmetric stands-alone relation described above.
- **Struct vs. a heading labeling a collection**: a heading that
  introduces a Stack (e.g. an `h2` above several independent `h3` items)
  is not in a Struct relation with any one member of that Stack.
- **Stack vs. Struct at cardinality two**: resolved by the stands-alone
  test applied between the two members themselves (§1, Stack).
- **Field vs. Section**: Field owns the presentation-rule scope; Section
  owns an outer document-level/background boundary that may span more than
  one Field. They coincide in the common case.
- **Ornament vs. meaningful content that merely looks decorative**: intent-
  dependent, not resolved by content type alone (see unresolved questions).

### 4. Non-responsibility (what DAM deliberately does not model)

Owned outside DAM, per the six-layer responsibility model
(`docs/design-dialogue/model-completion/2026-09-12-cross-layer-responsibility-design-dialogue.md`):

1. **Semantic content meaning** — produced upstream (a document author, a
   CMS, or an explicit producer contract such as
   `Period-Labs/Business-Model-Insight`'s Presentation Projection). DAM
   receives already-meaningful content; it does not decide what it means.
2. **Layout/arrangement mechanics** — grid vs. list vs. carousel,
   direction, wrapping, geometry. These are projections of Stack/Field, not
   part of their definitions.
3. **Visual styling** — color, shadow, typography, motion, concrete
   spacing values. Owned by Site Base CSS / Site Decoration CSS or the
   equivalent target-specific styling layer.
4. **Implementation mapping** — concrete HTML tags, ARIA attributes, CSS
   classes, or non-web target primitives (slide shapes, print blocks).

DAM's own layer is design relation (Struct, Stack, Ornament) and
composition/scope (Field, Section). A responsibility is not DAM's merely
because HTML/CSS happens to be able to express it.

### 5. Ambiguity representation

A case that does not cleanly satisfy any concept's invariants, or that
plausibly fits more than one classification depending on intent, is
represented explicitly as **unclassified/ambiguous**, with the specific
tension recorded (e.g. in the Pattern Library's Boundary cases field or a
Design Dialogue), rather than forced into the nearest available category.
Standing examples currently held in this state: a co-equal three-element
group that resists a principled binary decomposition into Struct roles; a
Japanese-title/English-title pair where the stands-alone test does not
clearly favor either side; content that is positioned like an Ornament but
may carry real meaning depending on authorial intent.

### 6. Confidence / uncertainty representation

Confidence is not a DAM concept in its own right; it is a property
attached to an assignment at the design-relation, composition/scope, or
implementation-mapping layer when that assignment was produced by
inference (an Analyzer or AI) rather than explicit authoring. Inferred
assignments SHOULD carry a confidence value; a value below a
project-defined threshold SHOULD route to human review rather than being
silently committed as authoritative. This generalizes the confidence
convention already used for AI-driven mapping in
`dam_docs/docs/ai-mapping.md` (retained legacy evidence) without changing
its shape.

### 7. Projection principles (HTML/CSS and beyond)

DAM concepts are defined without reference to any single target format.
An HTML/CSS example accompanying a definition is illustrative, never
definitional (§1, "Projection example" convention). A DAM concept must
remain applicable when the target has no equivalent tag or object at all —
demonstrated by the Struct pattern applied to a slide-based metric callout
with no `figure`/`figcaption` analogue
(`docs/design-abstraction-model-pattern-library.md`). This is what allows
DAM to sit upstream of `Period-Labs/Business-Model-Insight`'s Presentation
Projection contract (`dam_docs/docs/presentation-projection-handoff.md`)
without being redefined per target.

### 8. New instance vs. new pattern vs. model extension

Given a new case to classify:

1. **New instance** — the case fits an already-named pattern in the
   Pattern Library exactly (e.g. another image+caption occurrence). Add it
   as an example under that pattern. No model or vocabulary change.
2. **New pattern** — the case is fully explained by existing vocabulary and
   invariants (Struct's role count, the stands-alone test, Stack's
   positional equivalence, etc.) but is a content-type combination not yet
   named (e.g. "rating – review count"). Add a new named Pattern Library
   entry. No vocabulary or invariant change.
3. **Model extension** — the case cannot be classified under existing
   vocabulary without violating an established invariant (for example,
   requiring more than one Prime at a single level, or requiring an
   arbitrary, non-principled nesting choice, as with the co-equal-triad
   boundary case in §5). This requires a new Design Dialogue proposing a
   vocabulary or invariant change, reviewed with the same discipline used
   in Phase 2, before being canonicalized into this document.

A case in category 3 that has not yet been resolved is recorded as
**unclassified/ambiguous** per §5, not forced into category 1 or 2 for the
sake of appearing complete.

## Unresolved matters

See
`docs/design-dialogue/model-completion/2026-09-12-unresolved-questions.md`
for the full list, what would resolve each item, and why each remains
open. This specification is usable as-is; the unresolved items are
explicitly bounded rather than blocking use of the rest of the model.
