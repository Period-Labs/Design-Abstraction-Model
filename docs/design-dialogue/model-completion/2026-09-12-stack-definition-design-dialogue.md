---
pdm_version: "0.1"
id: dam-stack-definition
name: DAM Stack Definition Review
slug: dam-stack-definition
type: design.dialogue
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: informed_by
    target: dam-struct-definition
    evidence: "Applies the same relation-not-element framing used for Struct, and reuses its recursive-nesting resolution."
---

# DAM Stack Definition Review

Phase 2 of the model-completion work order. Scope: Stack only.

## Context

Unlike Struct, Stack's core claim is consistently supported across every
source examined: it is a relation between elements ("連続・反復して扱わ
れる関係"), not a wrapper/container element — the same `<p>` element may
or may not participate in a Stack depending on context
(`specification.md`; `DAM_Design_History_v2.md` lines 115–131; raw chat's
"relation model" turning point, `chat(1).md` ~line 13680). This point is
treated as settled and is not reopened here.

What remains open is more specific: does Stack mean strict repetition of
identical content types, a general sequence, an unordered collection, or a
layout concern — and where is the line between Stack (a DAM-level relation)
and the visual arrangement (grid, list, carousel) that implements it?

## Question

Is Stack repetition, sequence, collection, or layout — or some
combination — and how is structural recurrence separated from visual
arrangement?

## Exploration

### Evidence review across existing Stack patterns

`pattern-library.md` §2 lists six Stack patterns:

- **Card List** (§2.1) — homogeneous repetition: every member is the same
  Struct pattern (title-description) repeated.
- **Text Stack** (§2.2) — includes both "複数段落" (genuinely repeated,
  homogeneous paragraphs) and "リード文 + 本文" (lead + body) in the same
  category.
- **Feature Stack** (§2.3), **Information Stack** (§2.4), **FAQ Stack**
  (§2.5) — homogeneous repetition, same shape as Card List.
- **CTA Stack** (§2.6) — always exactly two members ("Primary CTA +
  Secondary CTA," "電話 + Web予約"), never an open-ended repeated list.

### Contradiction — CTA Stack and the "リード文 + 本文" case inside Text Stack do not fit a strict repetition definition

If Stack required literal content-identical repetition, CTA Stack (always
exactly two, always different content) would not qualify, and it is
already a named pattern in the corpus. Testing it against the Prime/Affix
stands-alone criterion (`2026-09-12-prime-affix-relational-definition-design-dialogue.md`):
a primary CTA ("book online") and a secondary CTA ("call us") are each
independently meaningful actions — neither is dependent on the other the
way an Affix depends on a Prime. It therefore fails the Struct test, which
is at least consistent with it not being a Struct — but that alone does
not establish it as a Stack in the "repetition" sense either.

"リード文 + 本文" (lead + body) is more ambiguous: a lead paragraph
introducing a body is arguably closer to an asymmetric Struct-like relation
(the lead frames/summarizes; the body is the full elaboration) than to
plain repetition of equivalent siblings. Its inclusion in Text Stack
alongside genuinely repeated paragraphs is a boundary case, not a settled
fit.

### Proposal — Stack is a relation of positional/role equivalence within a collection, independent of content homogeneity or visual arrangement

Reframing Stack, consistent with the raw chat's "relation, not element"
turning point (`chat(1).md` ~line 13680, "StackもNodeじゃない...どちらも
Relationでは？", explicitly treating Stack and Struct as the same *kind*
of thing — a relation, not a node): Stack is the relation that holds among
two or more elements that occupy **equivalent positions in a collection**
— each member plays the same structural role in the collection (e.g. "one
option among several," "one item in the list") — regardless of whether
their content is identical in shape.

Under this framing:

- **Card List, Feature Stack, Information Stack, FAQ Stack**: clear fit —
  every member plays the same role ("one card," "one feature," "one FAQ
  entry").
- **CTA Stack**: fits as a 2-member collection where both members play the
  same role ("one available action"), even though their content and
  emphasis (primary/secondary) differ. Cardinality of exactly two does not
  disqualify it — nothing in the proposed definition requires more than
  two members, only positional equivalence.
- **"リード文 + 本文" inside Text Stack**: does **not** cleanly fit —
  lead and body do not play the same role relative to each other (one
  frames, the other elaborates), which is closer to the asymmetric relation
  that defines Struct. **Outcome: this sub-case is flagged as
  mis-categorized** in the current Pattern Library and should be reviewed
  in Phase 3 rather than silently kept under Text Stack.
- **Sequence vs. unordered collection**: the proposed definition does not
  require a distinction between strictly ordered (FAQ list, where reading
  order may matter) and effectively unordered (a product grid, where
  member order is often presentationally arbitrary) collections at the DAM
  level. Whether members render as a vertical list, a grid, or a carousel
  is a Field/CSS-layer arrangement decision, not a Stack-defining property.

**Outcome: accepted.** Stack = a relation of positional/role equivalence
among members of a collection. Structural recurrence (the Stack relation
itself) is separated from visual arrangement (grid/list/carousel are
Field/implementation-layer projections of the same underlying Stack).
Content homogeneity is common but not required.

### Nesting

Consistent with the Struct review's recursive-composition resolution: a
Stack's members may themselves be Structs (Card List), Fields, or other
Stacks (e.g. a Stack of Feature Groups, each an Information Stack). No
counterevidence to this was found; it follows directly from treating Stack
and Struct as parallel relation types rather than element types.

## Outcomes

| Item | Disposition |
|---|---|
| Stack is a relation, not an element | Confirmed/settled (not reopened) |
| Stack requires content-identical repetition | Rejected — CTA Stack is evidence against this |
| Stack = positional/role equivalence among collection members | Accepted |
| Structural recurrence vs. visual arrangement (grid/list/carousel) | Separated — arrangement is a Field/implementation-layer concern |
| "リード文 + 本文" under Text Stack | Flagged as likely mis-categorized (closer to Struct); needs Phase 3 review |
| Stack members may be nested Structs/Stacks/Fields | Accepted, by extension from the Struct review |

## Canonicalization

Pending Phase 5. Required changes: (1) restate Stack's definition as
positional/role equivalence, not literal repetition; (2) explicitly state
that grid/list/carousel arrangement is a projection concern, not part of
Stack's own definition; (3) move or re-examine the "lead + body" example
currently under Text Stack in Phase 3. Not yet written into any canonical
document.
