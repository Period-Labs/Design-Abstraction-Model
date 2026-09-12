# DAM Model Completion — Claude Work Order

## Objective

Bring Design Abstraction Model (DAM) from its current draft state to a coherent, independently usable abstract model.

This is not a request to rewrite the existing documents for polish. Audit the repository, reconstruct the actual model, expose contradictions and missing boundaries, test alternatives against examples and counterexamples, and canonicalize only what survives that process.

Use the PDM `design.dialogue` specification as the process contract for design exploration. Do not let exploratory notes silently become the canonical DAM specification.

PDM reference:

- `Period-Labs/Project-Documentation-Model/spec/document-types/design-dialogue.md`

## Current repository state

The repository currently contains a draft corpus under `dam_docs/`, including:

- `dam_docs/docs/specification.md`
- `dam_docs/docs/pattern-library.md`
- `dam_docs/docs/roadmap.md`
- `dam_docs/docs/ai-mapping.md`
- `dam_docs/docs/perceptual-scale-hypothesis.md`
- `dam_docs/docs/presentation-projection-handoff.md`
- `dam_docs/chat(1).md`

Treat all of these as source material until their authority is established. In particular, do not assume that the current `specification.md` is internally consistent merely because it is named Specification.

## Design intent to preserve

DAM exists to abstract recurring design structures and relations before concrete HTML/CSS or other implementation projections.

The current vocabulary includes at least:

- Section
- Field
- Struct
- Prime
- Affix
- Stack
- Ornament

The model has also explored:

- semantic / structural / layout / visual responsibility boundaries;
- DAM classes as a CSS API rather than visual class names;
- Site Base CSS and Site Decoration CSS;
- hiding utility-framework implementation details behind a project abstraction layer;
- HTML as one projection rather than the model itself;
- AI mapping, analyzer, linter, refactor and compiler applications;
- extension from web design toward graphic / presentation / other visual design.

These are starting hypotheses, not protected conclusions.

## Required working area

Create and use:

`docs/design-dialogue/model-completion/`

This directory is a storage projection only. The PDM type and document metadata determine meaning; the folder name does not.

Use Design Dialogue records for material questions. Preserve proposals, reviews, contradictions, rejected alternatives, unresolved questions and canonicalization targets.

Do not use the Design Dialogue directory as a second canonical specification tree.

## Phase 1 — Repository audit

Read the entire repository before changing the model.

Produce an initial Design Dialogue that identifies:

1. statements that appear currently authoritative;
2. duplicated or conflicting definitions;
3. terminology that changed over time;
4. assumptions embedded only in examples;
5. implementation-specific rules presented as abstract-model rules;
6. unresolved questions already visible in the corpus;
7. concepts whose responsibility overlaps another concept;
8. examples that the current model cannot classify cleanly;
9. rejected or superseded ideas that should remain historically visible;
10. source material whose intended authority cannot be determined.

Do not resolve ambiguity by silently choosing the latest wording.

## Phase 2 — Core model review

Re-evaluate at minimum:

### Section

Determine whether Section belongs to DAM itself, is a semantic/document projection, or is only a useful mapping concept. Define its responsibility and non-responsibility.

### Field

Resolve what makes a Field a Field. Test whether background, spacing, width, decoration and visual grouping are consequences of Field or merely common projections. Clarify the Section/Field boundary.

### Struct

Re-test the core definition. In particular:

- Is Struct intrinsically binary?
- Is Prime/Affix an invariant or one useful projection?
- Does `content - CTA` genuinely have the same relation as `image - caption`?
- What distinguishes Struct from proximity, grouping, composition and layout?
- Can nested Structs be represented without ambiguity?
- What evidence is sufficient to infer Struct?

### Prime / Affix

Define these relationally rather than by visual strength. Test cases where the visually dominant element is not the semantic/reference element. Determine whether roles can reverse under another projection.

### Stack

Determine whether Stack means repetition, sequence, collection, layout, or some combination. Separate structural recurrence from visual arrangement.

### Ornament

Determine whether Ornament is a DAM structural concept, a semantic exclusion role, or a projection/accessibility concern.

### Cross-layer model

Make explicit which layer owns:

- semantic meaning;
- design relation;
- composition/grouping;
- layout;
- visual styling;
- implementation mapping.

DAM should not absorb a responsibility merely because HTML/CSS can express it.

## Phase 3 — Examples, counterexamples and boundary cases

For every core concept, maintain:

1. definition;
2. purpose;
3. responsibility;
4. non-responsibility;
5. relation to other concepts;
6. invariants;
7. valid examples;
8. counterexamples;
9. boundary cases;
10. implementation projections;
11. unresolved questions;
12. completion status.

Use the existing Pattern Library as evidence, but actively seek cases that break the model.

At minimum test:

- image + caption;
- subtitle + title;
- title + description;
- Japanese title + English title;
- company name + company information;
- content + CTA;
- repeated cards;
- paragraphs that happen to be adjacent;
- figure with free text rather than figcaption;
- nested heading groups;
- a hero with background ornament;
- a print/presentation composition that has no HTML analogue.

A concept is not complete merely because common web examples fit it.

## Phase 4 — Design Dialogue discipline

For each material uncertainty, record:

- Context
- Question
- Exploration
- Outcomes
- Canonicalization

Within Exploration, distinguish proposals, reviews, contradictions and open questions.

Accepted normative outcomes MUST be incorporated into the canonical DAM specification and linked from Canonicalization.

Rejected and unresolved alternatives MUST remain visible when they materially constrain future interpretation.

Do not create separate PDM DocumentTypes for Proposal, Review, Contradiction or Open Question unless the DAM exercise demonstrates that one needs independent identity/lifecycle. If that happens, document the requirement and feed it back to PDM rather than inventing a DAM-only convention.

## Phase 5 — Canonical DAM specification

After the audit and dialogue work, revise or reconstruct the canonical DAM specification.

The resulting specification must allow a human or AI, without access to the original conversations, to answer:

- What objects and relations exist in DAM?
- Which properties are invariant?
- Which distinctions are essential?
- What does DAM deliberately not model?
- How are ambiguous cases represented?
- How is confidence/uncertainty represented where inference is involved?
- How does DAM project to HTML/CSS without becoming an HTML/CSS model?
- How can it project to non-web design?
- When does a new case require a new instance/pattern versus an extension of the model?

Do not mark unresolved issues as solved for the sake of completion.

## Completion criteria

The model-completion pass is complete when:

- model-internal decisions that must be made are explicit;
- intentionally unresolved matters state why they remain unresolved and what evidence would resolve them;
- concept responsibilities do not overlap accidentally;
- examples and counterexamples have tested the definitions;
- implementation-specific concerns are separated from abstract-model semantics;
- rejected/superseded reasoning remains traceable;
- accepted outcomes are canonicalized into the DAM specification;
- the canonical specification can be applied without reading the design dialogues;
- a new example can be classified, marked ambiguous, or identified as requiring model extension by explicit rules;
- the exercise produces feedback on whether PDM `design.dialogue` is sufficient.

## Deliverables

At minimum produce:

- the model-completion Design Dialogue records;
- an audit of the current model and contradictions;
- the revised canonical DAM specification;
- updated Pattern Library examples/counterexamples where needed;
- an explicit unresolved-questions section or document;
- a short PDM feedback record stating whether `design.dialogue` was sufficient and what, if anything, should change.

## Git workflow

Work directly in the repository, preserving existing source material unless there is a clear migration/supersession reason.

Commit coherent stages rather than one opaque final rewrite.

Before completion, review the diff as a model change, not merely a documentation change. Confirm that no accepted rule exists only in Design Dialogue and that no exploratory statement has accidentally become normative.

Push the completed work and report:

- commit SHA(s);
- files added/changed;
- unresolved model questions;
- PDM Design Dialogue feedback;
- exact path to the main completion instruction and resulting canonical specification.
