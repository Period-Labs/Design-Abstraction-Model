---
pdm_version: "0.1"
id: dam-pattern-library
name: DAM Pattern Library
slug: dam-pattern-library
type: provisional.unknown
status: draft
created_at: 2026-09-12
updated_at: 2026-09-12
owners:
  - period-labs
relations:
  - type: related_to
    target: dam-model-completion-repository-audit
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
provisional:
  proposed_type: pattern-library
  reason: >-
    No PDM Core type is registered for a maintained example/counterexample
    corpus that provides evidence for a specification without itself being
    normative or a bounded dialogue. `specification.core` doesn't fit (this
    is not normative). `design.dialogue` doesn't fit (this is not a bounded
    question with proposals/outcomes; it is a growing evidence set).
    Recommend PDM consider a registered evidence-corpus type if this
    recurs across projects — noted for the Phase 5 PDM feedback record.
  discovered_by: dam-model-completion-work-order
  discovered_at: 2026-09-12
---

# DAM Pattern Library (Model-Completion Revision)

Phase 3 of the DAM model-completion work order. This document is evidence
for the future canonical DAM specification (Phase 5); it is not itself
normative, and it does not override any Phase 2 Design Dialogue outcome —
where a Phase 2 outcome is confirmed or changed by evidence found here,
that is stated explicitly and the source dialogue is updated to match
(see the Section entry below).

The legacy `dam_docs/docs/pattern-library.md` remains as retained,
non-canonical source evidence per the repository-audit Design Dialogue. It
is used here as a starting point, not silently replaced.

## Template (extends the legacy 7-field template with the 12 fields the work order requires)

For each concept: Definition; Purpose; Responsibility; Non-responsibility;
Relation to other concepts; Invariants; Valid examples; Counterexamples;
Boundary cases; Implementation projections; Unresolved questions;
Completion status.

---

## Struct

**Definition.** An asymmetric two-role relation between a Prime and an
Affix, where the Affix does not stand alone as independently meaningful
content and the Prime does. Either role's content may itself be a nested
Struct, Stack, or group (`2026-09-12-struct-definition-design-dialogue.md`).

**Purpose.** To name the recurring "one thing plus its attached other
thing" relation that appears across unrelated content types (image+caption,
title+description, product+price, ...) so a site can style the relation
once rather than per content type.

**Responsibility.** Declaring which of two co-located elements is the
reference (Prime) and which is dependent/attached (Affix), independent of
HTML tag, visual size, or content type.

**Non-responsibility.** Struct does not decide layout/arrangement (Field's
and the target renderer's job), does not decide visual styling (Site
Base/Decoration CSS's job), and does not decide content meaning (owned
upstream of DAM).

**Relation to other concepts.** Contained within a Field. May be a member
of a Stack (repeated Struct instances). Does not include Ornament content.

**Invariants.** Exactly two roles (Prime, Affix) at any one level of
composition. An Affix's meaning is incomplete or referentially void when
isolated from its Prime.

**Valid examples.**

- image – caption; title – description; subtitle – title (reversible, see
  Prime/Affix entry); title-ja – title-en; company – information;
  content – CTA; icon – label; avatar – name; product – price;
  question – answer. (Carried from `dam_docs/docs/pattern-library.md` §1;
  re-confirmed against the stands-alone test, not merely re-copied.)
- **Nested Struct**: Prime = product image; Affix = a nested Struct whose
  own Prime is the item title and whose own Affix is a short caption
  (e.g. a search-result card showing image, then title-over-caption
  stacked beside it). Evidenced only in the raw source conversation
  before this revision (`dam_docs/chat(1).md` ~lines 9387–9399,
  "ImageTitleCaption"); now given a citable pattern-library entry.
- **Figure with free text instead of `<figcaption>`**: still Struct
  (image-caption); the relation is unchanged by which HTML tag carries the
  affix text. (Required Phase 3 test case; previously only implicit in
  `ai-mapping.md`'s linter example, now a first-class pattern entry.)
- **Print/presentation composition with no HTML analogue**: a slide metric
  callout (large value + small label, no `figure`/`figcaption` equivalent
  available) is still a Struct (Prime = value, Affix = label). (Required
  Phase 3 test case; supports the cross-layer finding that Struct is
  target-format-independent.)

**Counterexamples.**

- **Two adjacent but unrelated paragraphs** (required Phase 3 test case):
  not a Struct. Neither paragraph is dependent on the other; removing
  either leaves the remaining one fully meaningful. This is plain content
  flow, not Struct.
- **A section heading labeling several independent list items** (required
  Phase 3 test case, "nested heading groups"): an `h2` introducing a list
  of `h3` items is not a Struct between the `h2` and any one `h3` — the
  `h2` relates to the whole collection (a Stack), not to one member in an
  asymmetric pair. Where an `h3` pairs with its own directly-following
  answer/description, *that* pair is its own Struct; the outer heading is
  not part of it.

**Boundary cases.**

- **Co-equal triads** (e.g. icon + number + label in a stat display):
  genuinely ambiguous under the current binary-with-nesting rule — no
  principled way to choose which two of the three nest inside the other.
  Recorded as unresolved rather than forced into a decomposition
  (`2026-09-12-struct-definition-design-dialogue.md`, Proposal A review).
- **Product-Price** and **Content-CTA**: boundary cases for the *inference*
  rule, not for Struct's definition — the visually dominant element
  (price, CTA button) is routinely not the Prime. See the Prime/Affix
  entry below.

**Implementation projections.** HTML: `figure`/`figcaption`, `header`+
heading+paragraph, `dl`/`dt`/`dd`, etc., chosen per document semantics —
never definitional. Non-HTML: any target renderer's equivalent grouping
primitive (slide text boxes, print blocks).

**Unresolved questions.** Co-equal triad decomposition (above); whether a
general "sufficiency rule" for AI inference of Struct (proposed in the
Struct dialogue) holds up against a wider sample than tested here.

**Completion status.** Core definition and role-count invariant: accepted.
Nesting: accepted and now evidenced with a citable example. One boundary
case (co-equal triads) intentionally left open, not solved for the sake of
completion.

---

## Prime / Affix

**Definition.** Prime is the role occupied by whichever side of a Struct
remains independently meaningful in isolation ("stands alone"). Affix is
the role occupied by the side that does not.

**Purpose.** To assign Struct's two roles by a test that does not depend
on visual weight, tag choice, or content type — see the contradiction this
corrects, below.

**Responsibility.** Role assignment within a given Struct instance, for a
given communicative intent.

**Non-responsibility.** Prime/Affix does not imply visual size, position,
or styling — those are Site Base/Decoration CSS concerns, applied *to* a
role, not defining it.

**Relation to other concepts.** Exists only inside a Struct. Not
applicable to Stack members (which relate to each other by positional
equivalence, not by Prime/Affix) or to Ornament (excluded from the
relation entirely).

**Invariants.** Every Struct instance has exactly one Prime and one Affix
at that level of composition. Which named entity plays which role is not
fixed by content type or pattern name; it is determined per instance by
the stands-alone test.

**Valid examples.** Product name (Prime) / price (Affix) under ordinary
product-listing intent; content (Prime) / CTA (Affix) under ordinary
informational intent; image (Prime) / caption (Affix).

**Counterexamples (to the wrong, visual-strength-based inference rule —
not to Prime/Affix itself).**

- **Product-Price**: price is routinely styled larger/bolder/accent-colored
  than the product name, yet the product name is Prime by the stands-alone
  test (a bare price with no referent communicates nothing). An inference
  procedure that used visual strength as a primary signal would get this
  backwards.
- **Content-CTA**: CTA buttons are routinely the most visually prominent
  element by design, yet content is Prime by the stands-alone test (a bare
  "learn more" with nothing to learn more about is not independently
  meaningful).

**Boundary cases.**

- **Subtitle-Title**: role can genuinely reverse depending on context —
  a small overline label can become Prime if the composition's actual
  communicative point is the label (e.g. a category tag that is itself the
  navigation target) rather than the larger heading beside it. Accepted as
  a real, context-dependent reversal, not an error state.
- **Discount-banner reframing of Product-Price**: "¥500 OFF — [product]"
  can flip which side stands alone (the discount claim becomes
  independently meaningful; the product name becomes the qualifier).
  Confirms named patterns describe defaults, not invariants.
- **Japanese title / English title**: both sides can often stand alone
  reasonably well as headings on their own, making the stands-alone test
  weak here. Left unresolved (see the Prime/Affix dialogue) rather than
  assigning a rule not supported by evidence.

**Implementation projections.** `.prime`/`.affix` classes or equivalent;
never the source of truth for which role something plays.

**Unresolved questions.** JP/EN title symmetry (above); whether a
confidence-weighted version of the stands-alone test is needed for
Analyzer use when the test's answer is itself close/ambiguous.

**Completion status.** Definition and the correction to the visual-
strength inference signal: accepted. One boundary case (JP/EN symmetry)
explicitly open.

---

## Stack

**Definition.** A relation of positional/role equivalence among two or
more members of a collection; members need not be content-identical.

**Purpose.** To name "these are equivalent slots in a collection" as a
DAM-level fact, separately from how that collection is visually arranged.

**Responsibility.** Declaring collection membership and role-equivalence
among members.

**Non-responsibility.** Stack does not decide grid/list/carousel
arrangement, direction, or wrapping — those are layout-layer projections
of the same Stack relation
(`2026-09-12-cross-layer-responsibility-design-dialogue.md`).

**Relation to other concepts.** Members are typically Structs (Card List,
FAQ Stack) but may be plain content (Text Stack's genuinely repeated
paragraphs) or other Stacks/Fields.

**Invariants.** At least two members occupying equivalent positions in the
collection. Content homogeneity is not required.

**Valid examples.** Card List, Feature Stack, Information Stack, FAQ Stack
(carried from `dam_docs/docs/pattern-library.md` §2, re-confirmed). **CTA
Stack** (Primary + Secondary CTA): explicitly re-confirmed as a valid
Stack under the positional-equivalence definition even though it always
has exactly two, content-different members — cardinality and content
homogeneity are not requirements. **Repeated cards** (required Phase 3
test case): Card List, directly.

**Counterexamples / mis-categorization found in this pass.** "リード文 +
本文" (lead + body), currently filed under Text Stack in the legacy
pattern library, does not fit positional/role equivalence — a lead frames
and a body elaborates, which is an asymmetric relation closer to Struct.
Flagged for removal/relocation out of Stack in any future edit of that
legacy file (not edited here, since it remains retained legacy evidence;
recorded as a finding instead).

**Boundary cases.** Whether a Stack of two members (like CTA Stack) is
meaningfully different from a Struct of two members is a real modeling
question: the distinguishing test used here is the same stands-alone test
used for Prime/Affix — if *both* members stand alone independently
(Primary CTA and Secondary CTA both do), it is a Stack of role-equivalent
members, not a Struct; if one is dependent on the other, it is a Struct.

**Implementation projections.** List, grid, carousel, repeated blocks —
all valid projections of the same underlying Stack relation; the choice is
not part of Stack's own definition.

**Unresolved questions.** Whether ordered vs. unordered collections need a
DAM-level distinction at all, or remain purely a layout concern in every
case (tentatively: purely layout, not reopened without a counterexample).

**Completion status.** Definition, invariant, and the Stack-vs-Struct
disambiguation test: accepted. One mis-categorized legacy example flagged,
not yet corrected in the legacy file itself.

---

## Field

**Definition.** A bounded scope within which a consistent set of visual-
presentation rules is applied.

**Purpose.** To let a site declare "how this area looks" once, independent
of what semantic Section it happens to sit inside.

**Responsibility.** Establishing the scope boundary for presentation
rules (background, spacing, width, decoration, grouping are consequences
of this scope, not the definition of it —
`2026-09-12-section-field-boundary-design-dialogue.md`).

**Non-responsibility.** Field does not decide document-level semantic
division (Section's job, when Section and Field diverge) and does not
decide the content's meaning.

**Relation to other concepts.** Contains Struct/Stack/Ornament instances.
Nested inside a Section (0-or-1 Section per Field is not required; a Field
may exist without an enclosing Section being materially distinct from it —
see Section, below).

**Invariants.** A Field always defines at least one presentation rule
scope (even if that scope is "inherit everything, constrain only width").

**Valid examples.** Hero Field, Feature Field, Product Field, Company
Field, CTA Field, Footer Field (carried from
`dam_docs/docs/pattern-library.md` §3).

**Counterexamples.** An element with no distinguishable presentation-rule
boundary from its parent (e.g. a plain inline `span` with no independent
spacing/background/width rule) is not a Field — it is just content inside
whatever Field already applies.

**Boundary cases — resolves the Section/Field open question.** A single
"Company Section" sharing one continuous background band was previously
modeled in the legacy pattern library as one Company Field containing
company text plus "map ornament or media." Re-examined here: the company
text block (max-width constrained, standard padding) and an embedded map
(commonly full-bleed, zero padding, breaking out of the standard content
width) apply **different** presentation-rule scopes while sharing the same
background/Section-level context. This is a genuine, concrete case of one
Section containing two distinct Fields (a "Company Information Field" and
a "Map Field"), which the Section/Field dialogue required before treating
Section as demonstrated rather than hypothetical. This finding **updates**
that dialogue's Outcome — see the amendment appended to
`2026-09-12-section-field-boundary-design-dialogue.md`.

**Implementation projections.** A `div`/`section` wrapper with its own
class scope; not itself a fixed HTML element choice.

**Unresolved questions.** None beyond what Section still carries (below).

**Completion status.** Definition and defining-property-vs-consequence
distinction: accepted. Section-boundary evidence: now demonstrated (see
above), upgraded from the Phase 2 "unproven hypothesis" status.

---

## Section

**Definition.** An optional outer grouping used when a document-level
context boundary (typically a shared background or whitespace band) does
not coincide one-to-one with a single Field's presentation-rule scope.

**Purpose.** To let one shared document-level visual context (e.g. one
background color band) host more than one internally-differently-treated
Field, without forcing every presentation-rule change to also be a
document-division.

**Responsibility.** Owning the outer, typically background/whitespace-
level boundary; grouping one or more Fields under it.

**Non-responsibility.** Section does not itself define presentation rules
for its contained content beyond the outer boundary — that is delegated to
its Field(s). When a page's semantic division and visual-treatment scope
coincide 1:1 (the common case), Section and Field boundaries coincide and
only one wrapping level is materially observable; this is expected, not a
modeling failure.

**Relation to other concepts.** Contains one or more Fields.

**Invariants.** (Provisional, given only one worked example exists so
far.) A Section's boundary must be demonstrable independently of any one
Field's boundary — i.e. removing the Field-level distinctions should still
leave a recognizable outer boundary (the shared background).

**Valid examples.** The Company Section / Company-Information Field +
Map Field split described under Field, above — currently the corpus's
**only** positive example of Section adding something Field alone does
not.

**Counterexamples.** Any of the existing "Field patterns" (Hero, Feature,
Product, CTA, Footer) used as a single, undivided area — these remain
valid as Field-only cases where Section's boundary coincides exactly with
the Field's and is not separately observable; they are not evidence that
Section is unnecessary, but they are also not evidence that it is.

**Boundary cases.** The legacy pattern library's total absence of Section
examples (§8 of the repository audit) is now partially, not fully,
addressed — one worked example exists where zero did before. Whether
Section earns its place as a first-class DAM concept versus a convenience
grouping should be revisited if further pattern-gathering keeps failing to
produce additional independent examples.

**Implementation projections.** `<section>` where document semantics
support it; not equivalent to Section by tag name alone
(`specification.md` already states this correctly).

**Unresolved questions.** Whether one example is sufficient evidence to
keep Section as a permanent, first-class concept, or whether it should
remain conditionally retained pending more examples. Not resolved here;
recorded as still-open for Phase 5 to decide with fuller evidence-gathering
time than this pass had.

**Completion status.** Upgraded from "zero evidence" (Phase 1/2) to "one
worked example" (Phase 3). Not yet at the evidentiary bar the rest of the
vocabulary meets; flagged explicitly rather than treated as solved.

---

## Ornament

**Definition.** A classification marking an element as excluded from the
meaning-bearing content graph that Struct/Stack/Field organize — not a
peer relational concept alongside them
(`2026-09-12-ornament-definition-design-dialogue.md`).

**Purpose.** To let purely decorative content (background art, dividers,
pattern fills) be explicitly excluded from semantic/Struct/Stack
processing rather than accidentally treated as a Prime, Affix, or Stack
member.

**Responsibility.** Marking semantic exclusion.

**Non-responsibility.** Ornament does not participate in Prime/Affix or
Stack relations with meaningful content — a background ornament behind a
hero title is not that title's Affix (required Phase 3 test case,
confirmed here and in the Struct dialogue).

**Relation to other concepts.** Coexists inside a Field alongside
Struct/Stack instances, without relating to them.

**Invariants.** Carries no content-graph meaning; consequently requires no
Prime/Affix or Stack role assignment.

**Valid examples.** Background images/SVG, decorative borders, pattern
backgrounds, animation-only elements (carried from
`dam_docs/docs/pattern-library.md`/`ai-mapping.md`).

**Counterexamples.** Content that looks decorative but is actually
meaningful (e.g. a background photo that is itself the informative content
in some contexts, such as a real photo of a physical storefront used as
proof of location) is **not** Ornament merely because it is positioned
like one.

**Boundary cases.** The storefront-photo case above is left genuinely
ambiguous, dependent on authorial intent rather than an inspectable rule —
recorded as unresolved, consistent with the Ornament dialogue.

**Implementation projections.** `aria-hidden="true"`, `aside`, or
equivalent — a reliable consequence/signal of Ornament status, not its
definition.

**Unresolved questions.** The decorative-but-meaningful ambiguity, above.

**Completion status.** Definition and non-responsibility: accepted. One
ambiguous boundary case intentionally left open.

---

## Required Phase 3 test-case coverage

| Required test case | Covered under | Classification |
|---|---|---|
| image + caption | Struct | Valid example |
| subtitle + title | Struct / Prime-Affix | Valid example; role-reversal boundary case |
| title + description | Struct | Valid example |
| Japanese title + English title | Struct / Prime-Affix | Valid example; role-assignment left open |
| company name + company information | Struct | Valid example |
| content + CTA | Struct / Prime-Affix | Valid example; visual-strength contradiction case |
| repeated cards | Stack | Valid example |
| paragraphs that happen to be adjacent | Struct | Counterexample (not a Struct) |
| figure with free text rather than figcaption | Struct | Valid example (HTML-independent) |
| nested heading groups | Struct | Counterexample (heading labels a Stack, not a Struct member) |
| a hero with background ornament | Ornament / Struct | Boundary case (Ornament is not an Affix) |
| a print/presentation composition with no HTML analogue | Struct | Valid example (target-independent) |

## Completion status of this document

Struct, Prime/Affix, Stack, Field, Ornament: core definitions tested
against the full required case list, each with at least one explicitly
recorded open boundary rather than a forced resolution. Section: improved
from zero to one worked example; explicitly flagged as still
under-evidenced. Not a finished, closed corpus — Phase 5 should keep
adding examples rather than treating this list as exhaustive.
