---
pdm_version: "0.1"
id: dam-struct-definition
name: DAM Struct Definition Review
slug: dam-struct-definition
type: design.dialogue
status: active
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: informed_by
    target: dam-model-completion-repository-audit
    evidence: "Uses the Struct binary-vs-relational finding (§2) and nested-Struct finding (§4) as starting evidence."
---

# DAM Struct Definition Review

Phase 2 of the DAM model-completion work order. Scope: Struct only. This
document is non-normative; accepted outcomes are canonicalized into the
future canonical DAM specification (Phase 5), not here.

## Context

`dam_docs/docs/specification.md` currently defines Struct as "Prime と
Affix によって構成される二項の関係構造" (a binary relational structure
composed of Prime and Affix) and, separately, lists whether Struct should
be fixed as binary or opened to a general relational structure as an
unresolved pending item. The repository-audit Design Dialogue
(`2026-09-12-repository-audit-design-dialogue.md`, §2) found this exact
tension recurring, unresolved, across the raw origin conversation and both
history reconstructions — never cleanly settled by any source.

`pattern-library.md` provides 10 worked Struct patterns (image-caption,
title-description, subtitle-title, title-ja/title-en, company-information,
content-CTA, icon-label, avatar-name, product-price, question-answer) and 6
Stack patterns and 6 Field patterns, used here as evidence.

## Question

Is Struct intrinsically binary, or a general relational structure of which
binary is one common case? What is the actual invariant — the pairing
itself, or something the pairing is evidence of? What distinguishes Struct
from mere proximity, grouping, composition, or layout? Can nested Structs
be represented without ambiguity? What evidence is sufficient to infer a
Struct?

## Exploration

### Proposal A — Struct is binary at the role level, with recursive nesting

A Struct instance always has exactly two roles, Prime and Affix. Nothing
prevents the content occupying either role from itself being a nested
Struct, a Stack, or a group of elements — only the role count at any one
level of composition is fixed at two.

This reconciles the recurring tension noted in the audit, rather than
picking a side: the raw chat's "ImageTitleCaption" example (three visible
parts: image, title, caption — `chat(1).md` ~lines 9387–9399) is not a
counterexample to binarity if read as a Prime (image) whose Affix is
itself a nested Struct (title as Prime, caption as Affix) — two roles at
the outer level, two roles at the inner level, arbitrarily deep.

**Supporting evidence already in the corpus:**

- `pattern-library.md` §1.5 (Company-Information) already shows an Affix
  that is not a single element but a small group ("Affix が単一テキスト
  ではなく情報群になる代表例です") — the corpus already tolerates
  non-atomic role content without calling it a violation of Struct.
- `specification.md`'s worked example nests a Struct (`header.struct`
  containing `h1.prime` + `p.affix`) inside a Field that also contains a
  Stack of further Structs — nesting across Struct/Stack/Field already
  occurs structurally in the one example the spec provides; it is only
  Struct-inside-Struct-role that is untested.

**Review — where this breaks down:**

Not every multi-part case decomposes cleanly. Consider a stat/metric
display: an icon, a number, and a unit label (e.g. "★ 4.8 / 5"), where all
three feel co-equal rather than one clearly nesting inside another. Forcing
a binary decomposition requires an arbitrary choice — e.g. is it
Prime=icon, Affix=(number+label as a nested Struct), or
Prime=(icon+number as a nested Struct), Affix=label? Nothing in the model
as stated determines which pairing is "inner." This is a genuine
counterexample to treating binary-with-nesting as a complete resolution:
it works for cases with a clear primary/secondary/sub-secondary reading
order (image → title → caption has a natural reading order), but not for
cases where three elements are read as one flat unit.

**Disposition of Proposal A: partially accepted.** Binary-with-nesting is
adopted as the working structural rule (see Outcomes), but it is
explicitly not claimed to resolve every multi-element case; the metric
example above is retained as an open boundary case for the Pattern Library
(Phase 3), not silently absorbed.

### Proposal B — Prime/Affix is invariant to Struct, not one projection among several

The work order asks whether Prime/Affix is an invariant of Struct or
merely one useful projection of it. Current `specification.md` defines
Struct *as* "constituted by Prime and Affix" — the relation is not stated
independently of the two named roles, unlike, say, a hypothetical
role-agnostic "binary relation" that Prime/Affix would merely label.

No source examined (raw chat, history files, or current docs) describes a
Struct instance without a Prime and an Affix role, or a case where
identifying something as a Struct did not consist of assigning those two
roles. There is no evidence of Prime/Affix being "one useful projection"
among competing alternatives currently in use.

**Outcome of Proposal B: accepted.** Prime and Affix are the invariant
roles that constitute a Struct, not an optional lens applied to a more
primitive "Struct" notion. (This does not by itself resolve whether a role
may be reversible in a given instance — see the Prime/Affix design
dialogue, `2026-09-12-prime-affix-relational-definition-design-dialogue.md`.)

### Proposal C — Struct is distinguished from proximity/grouping/composition/layout by an asymmetric reference relation, not by adjacency

Tested against the work order's required boundary cases:

- **Two adjacent but unrelated paragraphs** ("paragraphs that happen to be
  adjacent"): both `specification.md` ("『2つ並んでいるもの』ではありませ
  ん") and the raw chat agree proximity alone is insufficient. If neither
  paragraph functions as a reference point for the other (neither is
  "baseline" and the other "attached"), there is no Struct — this is
  ordinary Stack-of-content or plain flow, not Struct. **This is the
  clearest, best-supported boundary rule found**: Struct requires that one
  side function as a semantically dependent attachment to the other (an
  Affix does not stand alone as a separate communicative unit; it modifies,
  qualifies, or supports the Prime). Grouping/composition/layout can
  co-occur with a Struct but do not by themselves constitute one.
- **A figure with free text instead of `<figcaption>`**
  (`ai-mapping.md`'s own worked example, `figure > text-node`): still a
  Struct (image-caption), because the *relation* (image is Prime, the text
  functions as its caption) is unchanged by which HTML tag carries it.
  This is a confirming case, not a counterexample — HTML tag choice is
  projection, not model.
- **Nested heading groups** (e.g. an `h2` section title followed by several
  independent `h3` item headings, as in an FAQ or list section): this is
  **not** a Struct between the `h2` and each `h3`. The `h2` labels a
  Section/Field or introduces a Stack; it does not form a one-to-one
  Prime/Affix pair with any single `h3` (there is no "attachment" relation
  to one specific item — it relates to the whole collection). Where each
  `h3` *does* pair with dependent content directly below it (e.g.
  `h3` + answer paragraph), that pair is its own Struct (question-answer or
  title-description), and the outer `h2` is Section/Field-level content,
  not part of any Struct. This is a useful negative case: a heading
  labeling a Stack is not automatically a Struct with the Stack's members.
- **A hero with background ornament**: the ornament is not an Affix to the
  hero's title — it carries no attached/dependent meaning relative to the
  title, it is excluded from the semantic reading altogether (see the
  Ornament design dialogue). Struct's non-responsibility includes anything
  the model treats as non-semantic; Ornament and Struct do not compete for
  the same content.
- **A print/presentation composition with no HTML analogue** (e.g. a slide
  with a large metric value and a small caption label, laid out with no
  `figure`/`figcaption` equivalent available in the target format): still
  representable as a Struct (Prime = value, Affix = label) — the relation
  does not depend on an HTML tag existing for it. This is supporting
  evidence that Struct is genuinely projection-independent, relevant to
  the Phase 2 cross-layer review and to the BMI/DAM boundary described in
  `presentation-projection-handoff.md`.

**Outcome of Proposal C: accepted.** The distinguishing test is an
asymmetric reference/attachment relation (one side is baseline/reference,
the other is dependent and does not stand alone as separate meaning),
tested positively across image-caption/content-CTA-style cases and
negatively against plain adjacency and heading-labels-a-collection cases.

### Open question — sufficient evidence to infer Struct (for AI/Analyzer use)

`ai-mapping.md` §Step 2/3 already lists usable signals: proximity, size
contrast, a visible primary/secondary reading, one element "receiving" the
other, the pair forming one meaning together, one side acting as a CTA,
language/notation variation between the two. Combined with Proposal C
above, a candidate sufficiency rule is:

> Two co-located elements are evidence of a Struct when (a) removing either
> one changes what the remaining element communicates (i.e. the Affix does
> not stand alone as independent meaning, or the Prime's meaning is
> incomplete/ less specific without the Affix), and (b) together they are
> read as one communicative unit rather than two.

This is proposed, not yet accepted — it has not been tested against a wide
enough Pattern Library sample to canonicalize as an Analyzer rule, and is
carried into Phase 3 for testing (including against the metric/stat
counterexample from Proposal A and the anti-pattern cases in
`pattern-library.md` §4).

## Outcomes

| Proposal | Disposition |
|---|---|
| A — binary-with-recursive-nesting | Partially accepted; retained as the working structural rule, with the co-equal-triad case (e.g. icon+number+label) explicitly left open, not silently resolved |
| B — Prime/Affix as invariant roles (not one projection among several) | Accepted |
| C — asymmetric reference/attachment relation distinguishes Struct from proximity/grouping/layout | Accepted |
| Evidence-sufficiency rule for inference | Proposed, unresolved — needs Phase 3 pattern testing before acceptance |

## Canonicalization

Pending. To be incorporated into the Phase 5 canonical DAM specification
as: (1) Struct's definition restated as "an asymmetric two-role relation
(Prime, Affix), each role's content itself possibly a nested Struct,
Stack, or group"; (2) the co-equal-triad boundary case documented as an
explicitly unresolved/ambiguous case rather than omitted; (3) the
inference-sufficiency rule held as proposed pending Phase 3 validation, not
canonicalized until then. Not yet written into any canonical document —
`specification.md` under `dam_docs/` remains legacy/evidentiary per the
repository-audit Design Dialogue and is not edited by this document.
