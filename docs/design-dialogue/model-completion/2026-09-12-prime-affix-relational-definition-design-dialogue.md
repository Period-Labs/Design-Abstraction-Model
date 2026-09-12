---
pdm_version: "0.1"
id: dam-prime-affix-relational-definition
name: DAM Prime/Affix Relational Definition Review
slug: dam-prime-affix-relational-definition
type: design.dialogue
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: informed_by
    target: dam-struct-definition
    evidence: "Depends on Struct Proposal C (asymmetric reference/attachment relation) as the working test for role assignment."
---

# DAM Prime/Affix Relational Definition Review

Phase 2 of the model-completion work order. Scope: Prime/Affix only.

## Context

`specification.md` already states Prime is not "the most important thing"
but rather whichever element the Struct treats as the reference/baseline
expression. `pattern-library.md` §1.3 (Subtitle-Title) notes, as a
one-line aside, that "Prime / Affix は文脈により入れ替わります" (roles can
invert depending on context), without stating a general rule for when or
why. `ai-mapping.md` §Step 3 lists inference signals for Prime/Affix
including "視覚的な強さ" (visual strength) alongside reading order, HTML
semantics, information centrality, and site-wide pattern repetition.

## Question

What actually determines which role an element takes — is it definable
independently of visual weight? Can the work order's target case (the
visually dominant element is not the reference/semantic element) be
demonstrated from existing evidence, and if so, does that mean
`ai-mapping.md`'s use of visual strength as an inference signal is wrong,
partially wrong, or merely a fallback? When and why do roles reverse?

## Exploration

### Contradiction — visual strength as an inference signal conflicts with the stated definition

`specification.md`'s Prime definition explicitly disclaims visual
importance as the criterion. `ai-mapping.md`'s inference procedure lists
visual strength as one of the signals used to infer which side is Prime.
These are in tension: if Prime is not "the most important/strongest," an
Analyzer that partly infers Prime from visual strength will sometimes
assign the role backwards.

This is demonstrable from patterns already in `pattern-library.md`, not
just hypothetically:

- **Product-Price** (§1.9): Prime is defined as the product name, Affix as
  the price. In common real layouts, the price is frequently rendered
  larger, bolder, and in an accent color specifically to draw attention —
  i.e. visually dominant — while the product name is comparatively plain.
  Visual strength points at price; the pattern's stated Prime is the
  product name.
- **Content-CTA** (§1.6): Prime is the content block, Affix is the CTA. CTAs
  are routinely designed to be the most visually prominent element on
  purpose (button color, size, contrast) specifically to drive action.
  Visual strength often points at the CTA; the pattern's stated Prime is
  the content.

Both are already-documented patterns, not edge cases invented for this
review. **This confirms the work order's target case exists in the
model's own evidence base**: the visually dominant element is routinely
not the reference/semantic element.

### Proposal — role assignment by a "stands-alone" test, independent of visual weight

Consistent with the Struct review's asymmetric-attachment criterion
(`2026-09-12-struct-definition-design-dialogue.md`, Proposal C): Prime is
the element that remains a complete, independently meaningful unit of
communication when isolated from the pair. Affix is the element whose
meaning is incomplete, referentially dependent, or contextually void
without the Prime.

Tested against the two contradiction cases above:

- Product-Price: "Product X" alone still communicates something (a named
  product). "¥1,650" alone, with no referent, communicates a price with no
  attached meaning. Product name passes the stands-alone test; price does
  not. Consistent with the pattern's stated assignment, independent of
  which one is visually larger.
- Content-CTA: the content block (a description, an offer, an explanation)
  stands alone as meaningful. "詳しく見る" (learn more) as an isolated CTA
  with no surrounding content is not independently meaningful — it only
  makes sense as an action attached to something. Consistent with the
  pattern's stated assignment.

**Outcome: accepted** as the primary, visual-weight-independent test for
Prime/Affix assignment. Visual strength is downgraded to a **weak,
unreliable fallback signal for AI inference**, not a definitional
criterion — see Canonicalization for the required correction to
`ai-mapping.md`'s inference procedure.

### Role reversal under different projections/contexts

The Subtitle-Title pattern's footnote ("roles can invert depending on
context") is generalizable, not pattern-specific, once role assignment is
defined by the stands-alone test rather than by a fixed per-pattern-name
label:

Example: `pattern-library.md` names one pattern "Product-Price" with a
fixed Prime=product/Affix=price assignment. But consider a discount
marketing banner whose entire communicative point is the discount amount
("¥500 OFF — [product name]"). Here "¥500 OFF" is arguably the
independently meaningful promotional message, and the product name now
functions as a qualifier identifying what the offer applies to — the
stands-alone test can flip depending on the actual communicative intent of
the composition, not the literal content types involved.

**Outcome: accepted, with a required correction to the Pattern Library.**
Named patterns such as "Product-Price," "Content-CTA," etc. describe the
**common/default** role assignment for that content-type pairing, not an
invariant law. The actual role in a given instance is determined by
applying the stands-alone test to that instance's communicative intent.
This must be stated explicitly in the Pattern Library (Phase 3), since the
current wording ("Prime: product / Affix: price") reads as fixed
assignment rather than a default.

### Open question — is there a case where the stands-alone test itself is ambiguous?

Not fully resolved here: for a JP-title/EN-title pair (§1.4), do both
sides pass the stands-alone test roughly equally (a Japanese heading and an
English heading can each stand alone as a heading), making Prime/Affix
assignment here closer to an arbitrary primary-language convention than a
structural fact? This is left open for Phase 3 pattern testing rather than
forced to a conclusion — recording it here satisfies the requirement not
to resolve ambiguity by silently choosing.

## Outcomes

| Item | Disposition |
|---|---|
| Visual strength vs. stated non-importance of Prime | Contradiction confirmed, demonstrated from existing patterns (Product-Price, Content-CTA) |
| Stands-alone test as the role-assignment criterion | Accepted |
| Visual strength as an AI-inference signal | Downgraded to weak/fallback signal; MUST NOT be a primary criterion in a future `ai-mapping.md` revision |
| Named patterns imply fixed Prime/Affix roles | Rejected as an implicit reading; roles are contextual defaults, not invariants of the pattern name |
| JP-title/EN-title stands-alone symmetry | Unresolved — carried to Phase 3 |

## Canonicalization

Pending Phase 5. Required changes when the canonical specification and
Pattern Library are (re)written:

1. State Prime/Affix's definition using the stands-alone test, not "basis
   of reference" language alone (which is compatible with, but does not by
   itself derive, the test).
2. Correct the AI Mapping inference procedure to demote visual strength
   from a listed criterion to, at most, a low-confidence fallback signal,
   explicitly flagged as unreliable given the Product-Price and
   Content-CTA counterexamples.
3. Add a note to every named Pattern Library entry that its Prime/Affix
   assignment is the common default, not an invariant, and may reverse
   under different communicative intent.

Not yet written into any canonical document.
