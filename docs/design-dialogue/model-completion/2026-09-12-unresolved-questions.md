---
pdm_version: "0.1"
id: dam-model-completion-unresolved-questions
name: DAM Model Completion — Unresolved Questions
slug: dam-model-completion-unresolved-questions
type: design.dialogue
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: informs
    target: dam-core-spec
    evidence: "Referenced from the canonical specification's Unresolved matters section rather than inlined there."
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
---

# DAM Model Completion — Unresolved Questions

A consolidated list of every item the Phase 1–5 model-completion pass left
intentionally unresolved, why, and what would resolve it. Per the work
order's completion criteria, these are stated with their reason for
remaining open and the evidence that would close them — not silently
marked solved.

## Struct

**Co-equal triads** (e.g. icon + number + label in a stat display) resist
the binary-with-recursive-nesting rule: no principled way currently
determines which two of the three elements nest inside the other.

- Why open: only one example type has been examined; forcing a
  decomposition without more evidence would be an arbitrary modeling
  choice, not a finding.
- What would resolve it: a wider sample of three--or-more-element cases
  from the Pattern Library, checked for whether a consistent rule emerges
  (e.g. nest by reading order, or by spatial containment) — or, if no rule
  emerges, a deliberate model extension (§8 of the core spec) adding a
  bounded n-ary case alongside the binary default.

**Inference-sufficiency rule** ("removing either side changes what the
remaining one communicates") is proposed but tested against only a
handful of patterns.

- Why open: Phase 3 validated it against existing named patterns, not
  against a corpus large enough to catch edge cases an Analyzer would
  actually hit.
- What would resolve it: running the rule against a substantially larger,
  independently collected set of real page/slide compositions and checking
  for false positives/negatives.

## Prime / Affix

**Japanese-title / English-title role symmetry**: both sides can often
stand alone reasonably well as headings, weakening the stands-alone test's
discriminating power for this specific pairing.

- Why open: no source examined (raw chat, history, current docs, or this
  pass's own testing) supplies a clear tie-breaking rule.
- What would resolve it: either evidence that one language side
  consistently behaves as the "referenced" one in practice (e.g. always the
  site's primary declared language), which would become a tie-break rule,
  or an explicit acceptance that this pairing is legitimately
  under-determined and should record both assignments as equally valid
  defaults.

## Stack

**"Lead + body" categorization**: currently filed under Text Stack in
`dam_docs/docs/pattern-library.md` (legacy, unedited), but the stands-alone
test suggests it behaves more like an asymmetric Struct-style relation
(lead frames, body elaborates) than a Stack of role-equivalent members.

- Why open: this pass flagged the mis-categorization but did not decide
  whether "lead + body" should become a new Struct pattern, a distinct
  third category, or remain a Stack under a different justification.
- What would resolve it: testing 3–5 concrete lead+body examples against
  both the Struct stands-alone test and the Stack positional-equivalence
  test and seeing which one consistently fits better.

## Field / Section

**Section's evidentiary weight**: raised from zero to one worked example
in this pass (a shared-background Company Section containing a
standard-width text Field and a full-bleed Map Field).

- Why open: one example is a substantially lower evidentiary bar than the
  rest of the vocabulary, which has 6–10 examples each.
- What would resolve it: actively collecting further independent
  multi-Field-per-Section examples across different site/target types; if
  none are found after deliberate search, reconsider whether Section
  should be merged into Field or demoted to a document/HTML-mapping
  convenience rather than a first-class DAM concept.

**Whether "Space" (the dropped top-level concept found in the raw origin
conversation and in `DAM_Design_History_Draft.md`'s own open-questions
list) should be revisited**: no source ever recorded why Space was
dropped, and Section's current thin evidentiary base leaves open the
possibility that Section is an underspecified remnant of that earlier,
broader idea rather than a fully independent concept.

- Why open: this is a question about the model's own history and
  possible gaps, not something resolvable from the evidence gathered in
  this pass.
- What would resolve it: revisiting this only if Section's evidentiary
  search (above) fails to produce further examples — at that point, it
  would be worth checking whether reintroducing a Space-like top-level
  concept (rather than deleting Section) better explains the corpus's
  actual usage.

## Ornament

**Decorative-but-meaningful content** (e.g. a background photo that is
itself informative in some contexts, such as proof of a physical
location): content type alone cannot decide Ornament status; it depends on
authorial/communicative intent.

- Why open: DAM currently has no mechanism for a producer to declare
  intent explicitly for this kind of case (contrast with
  `dam_docs/docs/presentation-projection-handoff.md`, where BMI/WRI can at
  least mark claim-level semantic roles for text content — no equivalent
  currently exists for images/media crossing the Ornament boundary).
- What would resolve it: deciding whether DAM should accept an explicit
  producer-supplied intent flag for this class of ambiguous media, as a
  model extension, or whether it should remain a per-instance human/AI
  judgment call recorded case-by-case in the Pattern Library.

## Cross-cutting

**Confidence threshold / human-review routing**: the core specification
states that inferred assignments below a "project-defined threshold"
should route to review, without defining that threshold or the review
mechanism.

- Why open: this is a deployment/tooling policy question, not a DAM
  modeling question; it depends on which Analyzer/Linter implementation
  consumes the model, which is future roadmap work (Phase 4/5/6 of
  `dam_docs/docs/roadmap.md`), not part of model completion itself.
- What would resolve it: defined when an Analyzer implementation exists to
  calibrate against.

**BMI Presentation Projection schema dependency**: DAM's stated input
boundary with BMI/WRI relies on
`Period-Labs/Business-Model-Insight/definitions/presentation-projection.schema.json`,
whose current state was not independently verified during this pass.

- Why open: out of scope for DAM's own model completion.
- What would resolve it: a cross-repository check against the live
  Business-Model-Insight repository, tracked separately if needed.
