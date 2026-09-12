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

Pending Phase 5. Required change: restate Ornament's definition
foremost as exclusion from the meaning-bearing content graph, with
`aria-hidden` explicitly labeled a consequence/signal rather than part of
the definition — mirroring, but not identical to, the Prime/Affix
correction (the signal itself is reliable here, only its documentary role
needs correcting). Not yet written into any canonical document.
