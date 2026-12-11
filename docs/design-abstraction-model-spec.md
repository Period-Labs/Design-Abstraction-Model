---
pdm_version: "0.1"
id: dam-core-spec
name: Design Abstraction Model — Core Specification
slug: dam-core-spec
type: specification.core
status: active
created_at: 2026-09-12
updated_at: 2026-10-03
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
  - type: related_to
    target: dam-model-completion-review-2026-09-12
  - type: related_to
    target: dam-model-completion-unresolved-questions
  - type: related_to
    target: dam-intent-expression-realization-model-2026-10-03
---

# Design Abstraction Model — Core Specification

This is the canonical DAM specification produced by the Phase 5
model-completion pass. It supersedes `dam_docs/docs/specification.md` as
the authoritative statement of the model, but does not delete or rewrite
that file — `dam_docs/docs/specification.md` remains as retained legacy
evidence per
`docs/design-dialogue/model-completion/2026-09-12-repository-audit-design-dialogue.md`.

Every normative statement below traces to an accepted Outcome in one of
the Design Dialogues listed in this document's `relations`. Where
something remains genuinely unresolved, it is stated as unresolved here,
not silently decided — full detail is in
`docs/design-dialogue/model-completion/2026-09-12-unresolved-questions.md`.

**Cycle 2 update (2026-09-12).** An independent review
(`2026-09-12-model-completion-review.md`) and a falsification-oriented
second cycle
(`2026-09-12-cycle-2-work-order.md`, Tracks A–D) tested four Cycle 1
points against independently observed real examples (not hypothetical
ones constructed for DAM). Four sections below (Prime/Affix, Struct,
Section, Ornament) were revised as a result; each carries a "(Cycle 2)"
note citing the amended Design Dialogue and the real evidence behind the
change.

## Purpose

DAM abstracts recurring design structures and relations that exist prior
to, and independently of, any single implementation projection (HTML/CSS,
print, presentation slides, native UI). It gives humans and AI a shared
vocabulary for relations, Intent, and Expression that can survive
translation across targets without collapsing them into implementation
details.

## Scope

In scope: the relational vocabulary (Section, Field, Struct, Prime, Affix,
Stack, Ornament), the invariants and distinctions that define them,
Intent and Expression framing, the conceptual Realization boundary between
Expression and perception, the responsibility boundary between DAM and its
projections, and the criteria for extending the model versus merely adding
evidence to it.

Target-specific layout mechanics, visual styling values, rendering,
device behavior, and physical/sensory realization remain outside the
relational Core. Their existence is nevertheless preserved by the
Expression–Realization model and MAY be operationally collapsed into a
Realization Black Box (see §4 and §5).

### Repository ownership and contribution boundary (Owner decision, 2026-12-11)

DAM is the independent abstract design model, not a shared project-design
repository. Consumer projects own their design discussions, Intent and
Expression decisions, specifications, ADRs, Site Manner, and realization
records, even when they use DAM vocabulary. Applying DAM does not grant
authority to update DAM, and does not require recording each application
or example in this repository.

A consumer MAY separately propose a generalized observation, independently
useful evidence, pattern or model-level question. Such a contribution must
state its abstraction, provenance and evidence, distinguish a new instance
from a new pattern or model extension under §9, and be explicitly reviewed
for admission. Project-specific records stay at their source; a reference
to that source is sufficient. No routine copying, automatic promotion,
or canonicalization of consumer design decisions. An approved DAM research
dialogue may use concrete examples as evidence, without assuming ownership
of the originating project's design.

This ownership boundary takes precedence over any consumer work order or
agent instruction directing routine project design records into DAM.

## Requirements

### 1. Vocabulary

Each concept is stated as a definition first. Any HTML/CSS or other
implementation projection is given afterward, under "Projection example,"
and is illustrative only — it is never part of the definition.

#### Struct

**Definition.** An asymmetric two-role relation between a Prime and an
Affix. The Affix's content is not a specific, self-sufficient unit of
communication without the Prime supplying its referent or missing value;
the Prime supplies that referent and anchors the pair's specific meaning.
Either role's content may itself be a nested Struct, a Stack, or a group
of elements. *(Cycle 2: this replaces the literal "stands-alone" wording
— see Prime/Affix, below.)*

**Multi-element decision procedure (Cycle 2).** When more than two
elements appear to participate in one composition: (1) test whether any
element is classifiable as Ornament by the redundancy test (below) —
remove it from consideration if so; (2) for the remaining elements, if a
natural reading/sequential order exists, nest by that order (outermost
first); (3) only a case with no removable Ornament, no natural order, and
no principled nested decomposition constitutes real pressure toward an
n-ary extension. No independently observed example has reached step 3 as
of this cycle — see
`2026-09-12-struct-definition-design-dialogue.md`, Cycle 2 amendment, for
the two real cases (a Slack stats widget, a Starbucks promo block) that
resolved at steps 1 and 2 respectively. The "co-equal triad" is therefore
a hypothetical, not a confirmed boundary case.

**Projection example.** `<figure class="struct"><img class="prime">
<figcaption class="affix">…</figcaption></figure>`. The HTML tag choice
follows document semantics; it is not what makes something a Struct.

#### Prime / Affix

**Definition (Cycle 2).** Prime and Affix are Struct's two roles,
distinguished by **asymmetric reference/contextual dependence**: Affix is
the role whose content is not a specific, self-sufficient communicative
unit without the Prime; Prime is the role that supplies the missing
referent or value. Literal grammatical stand-alone-ness is a **heuristic
signal only**, not the definition — real examples (a Wikipedia image
caption that is a complete historical sentence; a Wikipedia FAQ answer
that restates its own subject) show a grammatically complete,
independently readable Affix is common, not exceptional. See
`2026-09-12-prime-affix-relational-definition-design-dialogue.md`, Cycle 2
amendment, for the evidence.

Role assignment is per-instance and per-communicative-intent, not fixed by
content type or pattern name; the same content-type pairing (e.g. a
product name and a price) can take either assignment depending on what the
composition is actually communicating. Some real cases require a judgment
call even under this refined test (e.g. a bare statistic and its category
label, neither of which is fully self-sufficient alone) — this is
recorded as expected, not as a defect.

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

#### Section (demoted, Cycle 2)

**Definition.** A document/mapping-level convenience for grouping one or
more Fields under a shared document landmark (typically corresponding to
an HTML `<section>` or an equivalent target-specific landmark). Section is
**not** asserted to carry independent DAM-relational invariants beyond
this grouping — its earlier status as an evidenced first-class concept is
withdrawn.

**Evidentiary note (Cycle 2).** The Phase 3 "Company Section + Map Field"
example that previously supported Section's independent status was
**constructed to fit the model, not independently observed**, per
`2026-09-12-model-completion-review.md` Finding 4. A dedicated Cycle 2
search for a real instance of one shared visual scope containing multiple
differently-treated Fields did not find one (two real sites were checked
directly: Wikipedia, Starbucks). Wikipedia instead confirms the opposite
pattern independently and clearly: real document-semantic sections
routinely carry **no** distinct visual-treatment scope at all. See
`2026-09-12-section-field-boundary-design-dialogue.md`, Cycle 2 amendment,
for full evidence and provenance. Section is retained in the vocabulary
because the Wikipedia-confirmed direction (semantic grouping without a
distinct visual role) is real and useful to represent, not because the
original justification (a Section spanning multiple visually distinct
Fields) was confirmed — it was not.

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

**Classification procedure — the redundancy test (Cycle 2).** Test an
element against the semantic content already established elsewhere in the
same composition (a heading, label, alt text, or other upstream-declared
meaning). If removing the element loses no information beyond what that
already-declared content states, classify it Ornament. If it carries
information the declared content does not, it is not Ornament, regardless
of visual styling or position. When no comparable declared content exists
to test against, represent the element's status as ambiguous/low-
confidence (§7) rather than defaulting to either classification. This
keeps Ornament an *inferred classification over upstream-declared
content*, never a DAM-authored decision about whether something has
meaning in the abstract. See
`2026-09-12-ornament-definition-design-dialogue.md`, Cycle 2 amendment,
for the real examples (a Slack icon correctly classified Ornament; a
Starbucks promo photo correctly classified as meaningful despite
decorative styling) that produced this procedure.

**Projection example.** `aside`, `aria-hidden="true"`, or an equivalent
non-web signal (e.g. a "decorative" flag in a target renderer's object
model).

### 2. Invariants

- Every Struct instance has exactly one Prime and one Affix at a given
  level of composition; deeper structure is expressed by nesting a Struct,
  Stack, or group inside a role (using the multi-element decision
  procedure, §1), not by adding a third role at the same level.
- An Affix's content is not a specific, self-sufficient communicative unit
  in isolation from its Prime; a Prime's content is (Cycle 2: reference/
  contextual dependence, not literal stand-alone-ness — §1).
- A Stack has at least two members occupying equivalent positions in a
  collection; content homogeneity across members is not required.
- A Field defines at least one presentation-rule scope.
- An Ornament carries no content-graph meaning and therefore has no
  Prime/Affix or Stack role, determined by the redundancy test (§1) against
  co-present declared content.
- (Withdrawn, Cycle 2) Section no longer carries an independent invariant
  of its own; it is a grouping convenience over Fields (§1, Section).

### 3. Essential distinctions

- **Struct vs. proximity/grouping/layout**: co-location alone (two adjacent
  paragraphs with no dependency between them) is not Struct. Struct
  requires the asymmetric reference/contextual-dependence relation
  described above.
- **Struct vs. a heading labeling a collection**: a heading that
  introduces a Stack (e.g. an `h2` above several independent `h3` items)
  is not in a Struct relation with any one member of that Stack.
- **Stack vs. Struct at cardinality two**: resolved by applying the
  reference/contextual-dependence test between the two members themselves
  (§1, Stack); if both are self-sufficient relative to each other, Stack;
  if one depends on the other, Struct.
- **Field vs. Section (Cycle 2)**: Field owns the presentation-rule scope
  and carries DAM-relational meaning; Section is a document/mapping
  convenience for grouping Fields and does not, on current evidence, carry
  independent DAM-relational meaning of its own (§1, Section).
- **Ornament vs. meaningful content that merely looks decorative**:
  resolved by the redundancy test (§1, Ornament) against co-present
  declared content where such content exists; genuinely intent-dependent
  and unresolved only when no comparable declared content exists to test
  against (see unresolved questions).

### 4. Intent / Expression / Realization model

This section defines the framing between DAM relations and their eventual
perception. The detailed rationale and accepted examples are recorded in
`docs/design-dialogue/2026-10-03-intent-expression-realization-model.md`.

The general relationship is:

```text
                         Intent
                           │
                 Context / Constraint
                           │
                           ▼
               Structure / Relation
                           │
                           ▼
             Expression Specification
                           │
                           ▼
              Realization Black Box
                           │
                           ▼
                Perceptual Input
                           │
                           ▼
                 Observer / Sensor
                           │
                           ▼
              Perceived Expression
```

**Intent.** Intent records why an Expression is sought or what should be
preserved through projection. Intent is deliberately broader than
"Design Intent": it may originate in information structure, cognition,
business purpose, interaction need, accessibility, content relation, or
design judgment. Intent is an optional but first-class input, not a
mandatory sequential stage. DAM MUST NOT invent an Intent merely to
explain an observed Expression.

**Expression Specification.** An Expression Specification states what
perceptual relation or quality is to be produced without prematurely
fixing an implementation mechanism. For example, `horizontal` can be an
Expression value describing a spatial relation relative to a presentation
surface; it is neither an Intent nor equivalent to CSS
`flex-direction: row`.

**Observer / Sensor.** Expression is relative to a means of sensing or
observing it. Human visual perception is a common profile, not a universal
assumption. Visual, auditory, haptic, assistive-technology, machine, and
other observation modes MAY be represented where material.

**Realization.** Realization is the process by which an Expression
Specification becomes input available to an Observer / Sensor. It may
contain design-system values, Skin values, library or implementation
adapters, implementation specifications, renderers, device realization,
and physical phenomena. These stages are not required to have identical
shape across targets.

**Perceived Expression.** Perceived Expression is the expression available
to and interpreted through the target sensing/perceptual system after
Realization. DAM does not currently require a complete cognitive model
beyond this boundary.

**Realization Black Box.** Narrow-scope design work MAY treat Realization
internals as a black box. This is an operational abstraction boundary, not
an assertion that the contained implementation, device, physical, or
sensory stages do not exist. The black box MAY be opened when required for
accessibility, color reproduction, print, calibration, device differences,
VR/spatial media, auditory/haptic output, or perceptual-failure analysis.

The same Intent MAY yield different Expressions under different Context
or Constraints, and an Expression MAY exist when its Intent is unknown,
implicit, habitual, inherited, or simply unrecorded. A responsive change
from one Expression to another can therefore be valid when the governing
Intent is preserved.

### 5. Non-responsibility (what DAM relational Core deliberately does not model)

Owned outside DAM's relational Core, per the six-layer responsibility model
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

DAM's relational Core owns design relation (Struct, Stack, Ornament) and
composition/scope (Field, Section). A responsibility is not part of that
relational Core merely because HTML/CSS happens to be able to express it.

The Expression–Realization framing in §4 does not transfer ownership of
all downstream mechanics into the relational Core. Instead, it preserves
their conceptual place in the complete model while allowing practical DAM
usage to black-box them.

### 6. Ambiguity representation

A case that does not cleanly satisfy any concept's invariants, or that
plausibly fits more than one classification depending on intent, is
represented explicitly as **unclassified/ambiguous**, with the specific
tension recorded (e.g. in the Pattern Library's Boundary cases field or a
Design Dialogue), rather than forced into the nearest available category.
Standing examples currently held in this state: a co-equal, unordered,
all-meaningful three-element group with no removable Ornament and no
natural nesting order — hypothetical as of Cycle 2, since no independently
observed instance has been found (§1, Struct); a Japanese-title/English-
title pair where the reference-dependence test does not clearly favor
either side; content positioned like an Ornament with no comparable
declared content available to run the redundancy test against (§1,
Ornament) — when comparable declared content exists, this case is now
resolved, not ambiguous.

### 7. Confidence / uncertainty representation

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

### 8. Projection principles (HTML/CSS and beyond)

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

### 9. New instance vs. new pattern vs. model extension

For DAM research or a separately admitted contribution (not routine consumer work), given a new case to classify:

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
   boundary case in §6). This requires a new Design Dialogue proposing a
   vocabulary or invariant change, reviewed with the same discipline used
   in Phase 2, before being canonicalized into this document.

A case in category 3 that has not yet been resolved is recorded as
**unclassified/ambiguous** per §6, not forced into category 1 or 2 for the
sake of appearing complete.

## Unresolved matters

See
`docs/design-dialogue/model-completion/2026-09-12-unresolved-questions.md`
for the full list, what would resolve each item, and why each remains
open. This specification is usable as-is; the unresolved items are
explicitly bounded rather than blocking use of the rest of the model.
