---
pdm_version: "0.1"
id: dam-intent-expression-realization-model-2026-10-03
name: DAM Intent / Expression / Realization Model
slug: dam-intent-expression-realization-model-2026-10-03
type: design.dialogue
status: accepted
created_at: 2026-10-03
updated_at: 2026-10-03
owners:
  - period-labs
relations:
  - type: extends
    target: dam-core-spec
  - type: informed_by
    target: dam-cross-layer-responsibility
  - type: informed_by
    target: dam-ls-will-design-judgment-observation-2026-09-20
---

# DAM Intent / Expression / Realization Model

## Context

DAM already distinguishes abstract design relations from layout, styling,
and implementation projection. The current Core specification also uses
"intent" as a classification signal, but Intent has not previously been
modeled as an explicit concept.

A further gap appears between a DAM relation such as Stack and a concrete
implementation such as CSS Flexbox. Terms such as `horizontal`,
`red`, or `12px` do not all belong to the same abstraction level.
In particular, `horizontal` is already a perceptual/spatial expression,
while `flex-direction: row` is an implementation specification rather
than a physical phenomenon.

The accepted model therefore separates:

- what relation or structure exists,
- why a particular expression may be wanted,
- what should be perceived,
- how that expression is realized,
- and what is ultimately perceived by an observer.

## Accepted model

The general model is:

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

Intent, Context, and Constraint are inputs to expression selection. They
are not mandatory sequential layers. An expression can exist when its
reason is unknown, implicit, habitual, inherited, or simply not recorded.

## Intent

**Intent** records why an expression is sought or what must be preserved
through projection.

Intent is deliberately not named "Design Intent". Its source may be
design judgment, information structure, cognition, business purpose,
interaction need, content relation, accessibility, or another upstream
requirement.

Examples include:

- preserve overview,
- enable simultaneous comparison,
- maintain equal weighting,
- reduce occupation of a constrained axis,
- emphasize,
- suppress,
- make an action discoverable.

Intent MUST NOT be fabricated merely because an expression exists.
Observed expression without an explicit or sufficiently supported reason
remains valid.

The same Intent can yield different Expressions under different Context
or Constraints. Conversely, the same Expression can be selected for
different Intents.

## Expression Specification

**Expression Specification** states what perceptual relation or quality is
to be produced, without prematurely fixing the implementation mechanism.

For example, a Stack of two role-equivalent items may be specified as a
visual spatial pair perceived as horizontal relative to the presentation
surface. `Horizontal` is therefore not the Intent and not the CSS
implementation; it is part of an Expression Specification.

A more explicit form may identify:

- observer class,
- sensory channel,
- perceptual domain,
- relation,
- arrangement,
- reference frame.

Example:

```yaml
structure:
  type: Stack
  cardinality: 2

intent:
  - compare
  - equal-weight

expression:
  observer: human
  sensory_channel: visual
  perceptual_domain: spatial
  relation: pair
  arrangement: horizontal
  reference_frame: presentation-surface
```

This form is intentionally more precise than ordinary production
notation. Operational tooling may use a shorter representation where the
omitted values are supplied by an explicit profile.

## Observer / Sensor

An Expression is meaningful only relative to a means of sensing or
observing it.

For ordinary visual design the practical default may be the human visual
system receiving visible electromagnetic radiation, but DAM MUST NOT
assume visual human perception as the only possible target.

Other realizations may target, for example:

- auditory sensing,
- haptic sensing,
- assistive-technology interpretation,
- machine sensing,
- non-screen visual media.

Observer / Sensor can therefore be explicit when needed and profiled or
black-boxed in ordinary narrow-scope design work.

## Realization

**Realization** is the process that turns an Expression Specification into
a stimulus available to an Observer / Sensor.

Depending on the target, Realization may contain:

```text
Design-system value
    ↓
Skin value
    ↓
Library / Implementation Adapter
    ↓
Implementation specification
    ↓
Renderer
    ↓
Device realization
    ↓
Physical phenomenon / stimulus
```

This is not a mandatory universal sequence. Some targets omit, merge, or
add stages.

Examples:

- CSS `flex-direction: row` is an implementation specification, not the
  physical realization of horizontal arrangement.
- CSS `#ff0000` is an encoded implementation value, not "red" itself and
  not emitted visible radiation.
- A UI library is an implementation adapter when it translates system or
  skin values into target-specific rendering behavior.

## Realization Black Box

For practical narrow-scope design work, the internal Realization chain MAY
be treated as a **Realization Black Box**.

Black-boxing is an operational abstraction boundary. It does **not** mean
that the contained stages do not exist, nor that DAM conceptually equates
an implementation value with a physical value.

The black box can be opened whenever the problem requires it, including
for:

- accessibility,
- color reproduction,
- print,
- device differences,
- calibration,
- VR/spatial media,
- auditory or haptic output,
- perceptual failure analysis.

This preserves a rigorous full model without forcing routine design work
to model optics, hardware, rendering engines, or human sensory physiology.

## Perceived Expression

**Perceived Expression** is the expression as available to, and interpreted
through, the target sensing/perceptual system after Realization.

DAM does not currently require a full cognitive model beyond this point.
If needed, the black box may be expanded further into stimulus, sensation,
perception, recognition, and interpretation. In ordinary DAM use these may
remain collapsed.

## Relationship to existing DAM Core

The existing DAM relational vocabulary remains valid:

- Struct,
- Prime / Affix,
- Stack,
- Field,
- Section,
- Ornament.

This model adds a framing around how those relations can become
expressions and eventually perceptions. It does not redefine Stack as
horizontal/vertical, does not move CSS into DAM relational definitions,
and does not make layout mechanics part of Stack itself.

The practical relationship is:

```text
DAM Relation / Structure
        │
        ├──── Intent
        ├──── Context
        └──── Constraint
        │
        ▼
Expression Specification
        │
        ▼
[ Realization Black Box ]
        │
        ▼
Perceived Expression
```

## Relationship to Design Judgment / Expression Policy

The LS WILL observation identified a candidate layer deciding how much of
a recognized distinction should become visually explicit.

This accepted model does not collapse that candidate into Intent.

A future Design Judgment / Expression Policy layer may select, suppress,
or modulate Expressions using Structure, Intent, Context, and Constraint.
Its exact normative status remains separate from this model and requires
additional evidence as already stated in the LS WILL observation.

## Consequences

1. `Intent` is a first-class concept, but not a mandatory stage.
2. The phrase "Design Intent" should not be used where the broader
   `Intent` concept is meant.
3. `Horizontal`, `vertical`, `muted`, `emphasized`, and similar
   terms are candidate Expression values, not Intent values.
4. CSS, utility classes, library props, renderer commands, and analogous
   target instructions are implementation specifications, not physical
   values.
5. Library mappings belong inside Realization as adapters.
6. The full physical/perceptual chain is conceptually preserved even when
   narrow design practice treats it as a black box.
7. A change of Expression that preserves Intent can be valid; responsive
   transformation is one important example.
8. No rationale should be invented merely to explain an observed physical
   or implementation expression.

## Outcome

**Accepted.** Add Intent, Expression Specification, Observer / Sensor,
Realization, Perceived Expression, and the Realization Black Box boundary
to the canonical DAM model while preserving the existing relational Core
and its definition/projection separation.
