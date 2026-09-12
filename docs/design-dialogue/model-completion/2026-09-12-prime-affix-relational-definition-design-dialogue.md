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
  - type: related_to
    target: dam-model-completion-review-2026-09-12
    evidence: "Amended per Finding 2 and Cycle 2 Track A using real observed examples."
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

Item 1 is superseded by the Cycle 2 amendment below. Items 2–3 stand.

## Amendment (2026-09-12, Cycle 2 — Track A)

The independent review (`2026-09-12-model-completion-review.md`,
Finding 2) argued the literal stands-alone test is too strong as a
definition-level invariant: many real Affixes are grammatically complete
and independently readable, yet still function relationally as an Affix.
`2026-09-12-cycle-2-work-order.md` Track A required testing this against
**independently observed** examples, not constructed ones, across (1)
literal independent meaningfulness, (2) referential dependence, (3)
contextual completeness, (4) communicative-role asymmetry, (5) whether
roles reverse under changed intent.

### Observed examples

- **Image + caption** — `https://en.wikipedia.org/wiki/Eiffel_Tower`
  (fetched 2026-09-12). Caption 1: "Seen from the Champ de Mars, 2009" —
  elliptical, not literally meaningful without the photo (fails test 1,
  confirms the original criterion). Caption 2: "First drawing of the
  Eiffel Tower by Maurice Koechlin including size comparison with other
  Parisian landmarks such as Notre Dame de Paris, the Statue of Liberty,
  and the Vendôme Column" — this is a **complete, independently meaningful
  historical statement** even without seeing the drawing. It passes test 1
  (literal meaningfulness) yet is unambiguously still an Affix (a caption)
  to its image by every other test: it is referentially anchored to "the
  drawing" as a specific object (test 2), it does not stand as its own
  topic of the article (test 3 — it is contextually subordinate to the
  image it describes), and it has no independent communicative role apart
  from describing that specific image (test 4). **This is a real,
  independently existing counterexample to the literal stands-alone test
  as a sufficient definition** — exactly the failure mode Finding 2
  predicted, now evidenced rather than asserted.
- **Question + answer** — `https://en.wikipedia.org/wiki/Wikipedia:FAQ/Main`
  (fetched 2026-09-12). "Can I rely on Wikipedia for advice on medical,
  legal, financial, safety, and other critical issues?" → "In a word, no."
  — fails test 1 outright ("In a word, no." is meaningless in isolation),
  confirms the original criterion cleanly. "How do I edit a page?" →
  "Editing most Wikipedia pages is easy! Simply click the 'Edit' tab at
  the top of a Wikipedia page..." — this answer **restates enough of its
  own subject** to be read and understood in isolation, again passing test
  1 while still being unambiguously an answer (referentially and
  contextually anchored to its specific question, tests 2–3). Confirms the
  same failure mode as the Eiffel Tower case, from an unrelated source and
  content type.
- **Content + CTA** — `https://stripe.com` (fetched 2026-09-12). Hero
  headline "事業成長を支える金融インフラ。決済から組込み型金融、エージェ
  ンティックコマースまで、企業の収益最大化を支援。" (Prime) + CTA "始める"
  (Affix). "始める" fails test 1 outright (meaningless alone: start what?).
  This case does **not** falsify the original criterion — included to show
  the failure mode is not universal, only for certain content types
  (short, referentially bound Affixes like CTAs and one-line negations
  fail to stand alone; longer descriptive Affixes like captions and FAQ
  answers often do stand alone grammatically).
- **Product + price (a "number + label" variant)** — `https://slack.com`
  (fetched 2026-09-12) stats widget: "7 億" (number) + "1 日に送信される
  メッセージ数" (label, "messages sent per day"). Test 1: neither side is
  fully self-sufficient alone — "7 億" (700 million) is a bare quantity
  with no stated referent; "1 日に送信されるメッセージ数" names a metric
  category but asserts no actual value. **Neither passes literal
  stands-alone-ness, yet together they form one fact.** This is a case the
  original binary test cannot classify at all (neither "stands alone"),
  which the refined criterion below resolves.

### Refined invariant (accepted)

The literal stands-alone/grammatical-completeness test is retained as a
**heuristic signal**, not the definition. The definition is restated as
**asymmetric reference/contextual dependence**: Affix is the role whose
content is not a specific, self-sufficient unit of communication without
the Prime supplying its referent or missing value — regardless of whether
the Affix's wording happens to be grammatically complete on its own. Prime
is the role that supplies that referent/value and anchors the pair's
specific meaning.

Applied to the Slack case: "1 日に送信されるメッセージ数" names the
category but has no value without "7 億"; "7 億" has no referent without
the category. Under literal stands-alone-ness neither qualifies as Prime.
Under reference/contextual dependence, the label supplies the durable
*frame* (what is being measured) and the number supplies the *specific
value* that completes it for this instance — read as Prime = label,
Affix = number, by analogy with Product-Price (name = durable identity,
price = the specific attached value). This assignment is offered as the
best fit found, not as a mechanically forced result — a case argued the
other way would not be unreasonable, and this is recorded as evidence that
role assignment can require judgment even under the refined criterion, not
as a fully closed case.

Role reversal under changed intent (test 5) was not newly tested against
an observed example this cycle (the discount-banner case from Cycle 1
remains a constructed illustration, not independently observed); this
sub-question is carried forward unresolved rather than counted as tested.

### Outcome (Cycle 2)

| Item | Disposition |
|---|---|
| Literal stands-alone test as the sole definition | **Rejected.** Two independent real sources (Wikipedia image captions, Wikipedia FAQ answers) show grammatically complete, independently readable Affixes. |
| Asymmetric reference/contextual dependence | **Accepted** as the definition; literal stands-alone-ness demoted to a heuristic signal, confirmed useful in the Stripe/CTA case but shown insufficient alone in the Eiffel Tower/FAQ cases. |
| Slack number/label assignment | Resolved as Prime = label, Affix = number, but explicitly flagged as a judgment call, not a mechanical result |
| Role reversal under changed intent | Not tested against real evidence this cycle; remains open |

### Canonicalization (Cycle 2)

Incorporated into `docs/design-abstraction-model-spec.md`: Prime/Affix's
definition is restated using reference/contextual dependence, with the
stands-alone test relabeled as a heuristic signal and the Eiffel
Tower/Wikipedia-FAQ evidence cited as the reason for the change.
