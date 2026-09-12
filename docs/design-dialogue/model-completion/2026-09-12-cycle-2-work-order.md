# DAM Model Completion — Cycle 2 Work Order

## Objective

Run a narrow, falsification-oriented second cycle against the four core assumptions identified by the independent review.

Do **not** repeat Phase 1 repository archaeology. Do **not** broadly rewrite the model. The goal is to try to break the current definitions with independently observed cases and only change the canonical specification where the evidence requires it.

Read first:

- `docs/design-abstraction-model-spec.md`
- `docs/design-dialogue/model-completion/2026-09-12-unresolved-questions.md`
- `docs/design-dialogue/model-completion/2026-09-12-model-completion-review.md`
- the existing concept-scoped Design Dialogues from Cycle 1

## Rule: observed evidence vs. constructed examples

For this cycle, distinguish strictly between:

- **observed example** — an independently existing design/page/slide/print composition not created to prove the model;
- **constructed example** — a hypothetical example created to test internal consistency.

Constructed examples are useful for logic testing but MUST NOT be counted as empirical evidence that a vocabulary concept recurs in real design practice.

Record provenance for every observed example sufficiently for another reviewer to identify what was examined.

Do not copy copyrighted creative material into the repository when a textual structural description and source reference is sufficient.

## Track A — Prime/Affix criterion

Challenge the current "stands-alone test."

Collect observed examples covering at least:

- title + description;
- question + answer;
- subtitle + title;
- alternate-language title pairs;
- product + price;
- content + CTA;
- image + caption.

For each, separately test:

1. literal independent meaningfulness;
2. referential dependence;
3. contextual completeness;
4. communicative-role asymmetry;
5. whether either role can reverse under changed intent.

Determine whether the canonical invariant should remain:

> Affix does not stand alone; Prime does.

or be refined toward a more general asymmetric contextual/reference-dependence rule.

Do not change terminology merely to make every case fit.

## Track B — Struct binarity vs. composition/grouping

Collect observed three-or-more-element compositions where Cycle 1's binary nesting appears arbitrary.

For each case, test in this order:

1. Is there actually no Struct among the elements?
2. Is there a Stack or nested Stack?
3. Is there a principled nested binary decomposition?
4. Is the relationship better described as composition/grouping rather than Struct?
5. Only if none of the above works repeatedly: is an n-ary Struct or a new relation required?

The burden of proof is on changing Struct's binary invariant.

If a recurring non-Struct composition relation appears, document it without immediately adding it to the canonical vocabulary. Determine whether it belongs to DAM core, Field/composition scope, or a downstream layout model.

## Track C — Field / Section

Do not use examples invented specifically for DAM.

Collect independently observed examples from multiple targets where possible:

- web;
- presentation/slide;
- print/editorial or other graphic design.

Search specifically for cases where:

- one larger contextual region contains multiple independently treated visual scopes;
- a visual-treatment scope exists without an obvious document-semantic section;
- document-semantic sections exist without distinct visual-treatment scopes.

Test whether the current distinction:

- Section = outer document/context boundary;
- Field = presentation-rule scope

is genuinely recurring and target-independent.

Possible outcomes include:

- keep both unchanged;
- redefine one or both;
- demote Section to a projection/mapping concept;
- merge Section into Field;
- recover a broader composition/space concept.

Do not prefer historical terminology merely because it existed earlier.

## Track D — Ornament authority

Test ambiguous media/content examples where the same visual object could be decorative or meaning-bearing depending on intent.

Separate:

- upstream producer intent;
- observable evidence;
- DAM inference;
- target accessibility/rendering consequence.

Determine whether Ornament is best specified as:

1. a producer-declared exclusion role;
2. an inferable classification over upstream meaning intent;
3. a DAM-owned semantic decision.

Reject option 3 if it conflicts with the canonical rule that semantic meaning is upstream of DAM.

Define how an ambiguous inferred Ornament assignment is represented without silently discarding meaningful content.

## Pattern Library requirement

Update the Pattern Library only with evidence that materially improves classification.

Add provenance and distinguish:

- observed;
- constructed;
- counterexample;
- boundary case.

If the existing PDM type mismatch for the Pattern Library blocks precise relations, do not invent a DAM-only metadata convention. Record the limitation for PDM.

## Completion criteria

Cycle 2 is complete when:

- each of Tracks A–D has been tested against independently observed examples;
- every canonical change is justified by evidence, not by preference;
- a constructed example is never presented as empirical support;
- unresolved issues are narrowed, removed, or reframed with explicit reasons;
- the canonical spec is changed only where a Cycle 2 outcome requires it;
- the PDM feedback record is updated if the exercise reveals new `design.dialogue` or evidence-corpus requirements.

## Stop condition

After completing the four tracks, canonicalization, tests/validation available in the repository, commits and push to `origin/main`, stop and report:

- commit SHA(s);
- canonical definitions changed;
- definitions tested but retained;
- unresolved model-level issues remaining;
- whether DAM can now be called model-complete;
- PDM feedback changes.
