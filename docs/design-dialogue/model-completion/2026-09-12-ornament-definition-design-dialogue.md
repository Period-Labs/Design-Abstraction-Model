---
pdm_version: "0.1"
id: dam-ornament-definition
name: DAM Ornament Definition Review
slug: dam-ornament-definition
type: design.dialogue
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: informed_by
    target: dam-struct-definition
    evidence: "Uses the hero-with-background-ornament boundary case established there (Ornament is not an Affix)."
  - type: informed_by
    target: dam-model-completion-repository-audit
    evidence: "Uses the audit finding (§7) that current docs blend Ornament's definition with its aria-hidden consequence."
  - type: related_to
    target: dam-model-completion-review-2026-09-12
    evidence: "Amended per Finding 6 and Cycle 2 Track D using real observed examples; introduces the redundancy test."
---

# DAM Ornament Definition Review

Phase 2 of the model-completion work order. Scope: Ornament.

## Context

`specification.md` defines Ornament as an element placed for visual
presentation rather than meaningful body content, with `aside` or
`aria-hidden="true"` as possible HTML implementations. `ai-mapping.md`
§Step 5 lists inference signals including background images, decorative
SVG, borders, pattern backgrounds, animation-only elements, and "読み上げ
不要な要素" (elements that don't need to be read aloud). The repository
audit (§7) found that current docs list `aria-hidden` closely enough to
the definition that a reader could mistake the accessibility attribute for
part of what makes something an Ornament, rather than a consequence of it.

## Question

Is Ornament a DAM structural concept (a positive relational role, like
Struct/Stack/Field), a semantic-exclusion role (a classification that
marks content as outside the meaning-bearing graph), or a projection/
accessibility concern (not really a DAM-level concept at all)?

## Exploration

### Proposal — Ornament is a semantic-exclusion role, not a structural relation

Struct describes a relation between two meaningful elements (Prime/Affix).
Stack describes a relation of positional equivalence among meaningful
collection members. Both are *positive* relational concepts — they
describe how meaningful content relates to other meaningful content.

Ornament does not participate in either kind of relation. The Struct
review's boundary case (hero with background ornament) established that a
background ornament is not an Affix to the hero title — it carries no
attached/dependent meaning relative to anything. Ornament instead answers
a prior, different question: "does this element belong to the meaning-
bearing graph at all?" It is a classification (in the meaning graph / out
of the meaning graph), applied *before* Struct/Stack/Field relations are
even considered for that element, not a peer structural concept alongside
them.

**Outcome: accepted.** Ornament is a semantic-exclusion role: it marks
that an element is excluded from the content graph that Struct/Stack/Field
organize, not a fourth kind of relation among included elements.

### Ornament's definition vs. its accessibility consequence

Testing whether `aria-hidden`/read-aloud-necessity is definitional or
consequential, the same way visual strength was tested for Prime/Affix:

The raw chat's phrasing (per background review, `chat(1).md` ~line 12933
region) defines Ornament by semantic emptiness first ("意味を持たない、
または本文情報ではない視覚装飾"), with `aria-hidden` presented as an HTML
consequence. Unlike the Prime/Affix visual-strength signal (which was
shown to be actively unreliable via the Product-Price and Content-CTA
counterexamples), **read-aloud-necessity is a comparatively good signal**
for semantic emptiness — screen readers are already designed around
conveying meaningful content to non-visual users, so "does not need to be
read aloud" tracks "carries no content-graph meaning" reasonably well in
practice. This is a different situation from Prime/Affix's visual-strength
problem and should not be flattened into the same correction.

**Outcome: accepted, with a distinction to preserve.** Ornament's
definition is semantic emptiness / exclusion from the content graph.
`aria-hidden` and "no read-aloud necessity" are consequences and a
reasonably reliable inference signal — unlike Prime/Affix's visual-strength
signal, this one is not flagged as unreliable, but it must still be stated
as a signal/consequence in the canonical wording, not folded into the
definition itself, so that an element requiring `aria-hidden` for reasons
unrelated to Ornament (if any exist) is not automatically misclassified.

### Open question — ambiguous ornament/content cases

Not resolved here: an image used primarily for visual atmosphere that also
happens to depict something informative (e.g. a background photo of an
actual store location) can be genuinely ambiguous between Ornament and
meaningful content, in a way that depends on authorial intent rather than
an inspectable content-type rule. This parallels the Prime/Affix
role-reversal open question and is left open for Phase 3 rather than
forced to a rule here.

## Outcomes

| Item | Disposition |
|---|---|
| Ornament as a structural relation vs. semantic-exclusion role | Resolved: semantic-exclusion role, not a peer of Struct/Stack/Field |
| `aria-hidden`/read-aloud-necessity as definitional vs. consequential | Resolved: consequential, but a reliable signal (unlike Prime/Affix's visual-strength signal) — distinction must be preserved in wording |
| Ambiguous ornament/content classification cases | Unresolved — carried to Phase 3 |

## Canonicalization

Incorporated into `docs/design-abstraction-model-spec.md` as described.
Superseded/extended by the Cycle 2 amendment below, which adds a concrete
classification procedure for the previously-unresolved ambiguous case.

## Amendment (2026-09-12, Cycle 2 — Track D)

The independent review (`2026-09-12-model-completion-review.md`,
Finding 6) required Ornament to be classified as either producer-declared,
an inferable classification over upstream intent, or a DAM-authored
semantic decision — rejecting the third option as inconsistent with the
canonical rule that semantic meaning is owned upstream of DAM.
`2026-09-12-cycle-2-work-order.md` Track D required testing this against
observed ambiguous media/content examples.

### Observed examples

- **Slack stats widget icons** — `https://slack.com` (fetched 2026-09-12).
  Each stat (e.g. "7 億" / "1 日に送信されるメッセージ数") is paired with a
  distinct icon. Test: does removing the icon lose any information not
  already present in the number+label text? No — the icon is illustrative
  of a category the text already names in full. **Classified Ornament.**
- **Starbucks promo image** — `https://www.starbucks.com` (fetched
  2026-09-12). An image of "Four fall drinks on a table" paired with
  heading "Fall is here. Cue the hits." Test: does removing the image lose
  information the heading text does not already convey? Yes — the heading
  does not specify which drinks or what they look like; the image is the
  only carrier of that specific visual/product information. **Classified
  meaningful content, not Ornament**, despite being styled and positioned
  like a typical decorative "hero" image. This is a real instance of the
  work order's target case: an object that could plausibly be decorative
  by position/styling alone, resolved correctly by testing content rather
  than position.

### Accepted classification procedure — the redundancy test

An element's Ornament status is tested against the semantic content
**already established elsewhere in the same composition** (a heading, a
label, alt text, or other upstream-declared meaning): if removing the
element loses no information beyond what that already-declared content
states, it is classified Ornament; if it carries information the
declared content does not, it is not Ornament regardless of visual
styling or position.

This satisfies Track D's constraint without violating the upstream-
semantic-meaning boundary: DAM is not deciding whether something has
meaning in the abstract (option 3, rejected) — it is checking for
redundancy against meaning the producer/upstream layer has already
declared (option 2, an inferable classification over upstream intent).
When no such upstream-declared content exists to compare against (e.g. an
image with no accompanying text at all), the redundancy test cannot run,
and the element's status should be represented as **ambiguous/low-
confidence** rather than defaulted to either classification — consistent
with the confidence/uncertainty handling already stated in the core
specification, and satisfying Track D's requirement not to silently
discard potentially meaningful content.

### Outcome (Cycle 2)

| Item | Disposition |
|---|---|
| Ornament as producer-declared / inferred / DAM-authored | **Resolved: inferred classification over upstream-declared content (option 2)**, never a DAM-authored semantic decision (option 3 rejected) |
| Classification procedure | **Accepted: the redundancy test** against co-present, already-declared semantic content |
| Cases with no comparable declared content | Represented as ambiguous/low-confidence, not silently classified either way |
| Decorative-but-meaningful ambiguity (Phase 2 open question) | **Narrowed, not fully closed**: resolved wherever comparable declared text exists (as in the Starbucks case); still open when no such text exists to compare against |

## Canonicalization (Cycle 2)

Incorporated into `docs/design-abstraction-model-spec.md`: Ornament's
entry now states the redundancy test as its classification procedure and
the ambiguous/low-confidence fallback for cases with no comparable
declared content.
