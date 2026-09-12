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
  - type: related_to
    target: dam-model-completion-review-2026-09-12
---

# DAM Model Completion — Unresolved Questions

A consolidated list of every item the model-completion pass left
intentionally unresolved, why, and what would resolve it. Per the work
order's completion criteria, these are stated with their reason for
remaining open and the evidence that would close them — not silently
marked solved.

**Cycle 2 update (2026-09-12).** A falsification-oriented second cycle
(`2026-09-12-cycle-2-work-order.md`, Tracks A–D) tested several of these
items against independently observed real examples. Entries below are
marked **(narrowed, Cycle 2)** or **(reframed, Cycle 2)** where evidence
changed their status; entries with no such marker were not touched this
cycle and remain exactly as before.

## Struct

**Co-equal triads (narrowed, Cycle 2).** Two independently observed
multi-element cases (a Slack stats widget; a Starbucks promo block) were
tested and both resolved without needing an n-ary Struct — one via
removing a redundant Ornament, one via order-based nesting. See
`2026-09-12-struct-definition-design-dialogue.md`, Cycle 2 amendment. The
question is downgraded from "a known boundary case resisting the model" to
"a hypothetical case with zero observed instances found despite a genuine
search."

- Why still open: absence of a found instance is not proof no instance
  exists.
- What would resolve it: a real, independently existing composition with
  three or more elements, no removable Ornament among them, and no natural
  reading/sequential order — if found, it would constitute real n-ary
  pressure per the decision procedure in
  `docs/design-abstraction-model-spec.md` §1 (Struct).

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

**Section's evidentiary weight (reframed, Cycle 2).** The Phase 3 example
that previously raised Section from zero to one worked example was
constructed, not independently observed, and is retracted as empirical
support (`2026-09-12-model-completion-review.md` Finding 4;
`2026-09-12-section-field-boundary-design-dialogue.md`, Cycle 2
amendment). A dedicated search (Wikipedia, Starbucks, plus general web
search) found no real instance of the pattern Section's independent
status depended on, and found confirming real evidence of the *opposite*
pattern (semantic sections with no distinct visual scope, on Wikipedia).
Section has been demoted in `docs/design-abstraction-model-spec.md` to a
document/mapping convenience, not an independently DAM-relational
concept — this is no longer an open question about Section's *status*, it
is resolved (demoted). What remains open is narrower:

- Why open: it is not established whether the demoted, weaker form of
  Section (grouping-only, no independent invariant) is itself sufficient/
  necessary, or whether Section should be removed entirely and represented
  purely as an implementation-mapping detail with no DAM vocabulary entry
  at all.
- What would resolve it: evidence either way — a real case where the
  grouping-only Section is doing useful work that Field alone cannot
  represent, or continued failure to find one, which would support full
  removal.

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

**Decorative-but-meaningful content (narrowed, Cycle 2).** A real test
case (a Starbucks promo photo styled like a decorative hero image but
carrying product information no surrounding text stated) was resolved
using the redundancy test: check the element against already-declared
content elsewhere in the composition; classify Ornament only if nothing is
lost by removing it. See
`2026-09-12-ornament-definition-design-dialogue.md`, Cycle 2 amendment.
This closes the case wherever comparable declared content exists to test
against. What remains open is narrower:

- Why open: the redundancy test cannot run when there is no comparable
  declared content at all (e.g. an image with no accompanying text,
  heading, or alt text to compare against) — that case still depends on
  authorial/communicative intent with no inspectable signal.
- What would resolve it: deciding whether DAM should accept an explicit
  producer-supplied intent flag for this narrower remaining class of
  media-with-no-comparable-text, or whether it should remain represented
  as ambiguous/low-confidence indefinitely (already the specified fallback
  in `docs/design-abstraction-model-spec.md` §6).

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
