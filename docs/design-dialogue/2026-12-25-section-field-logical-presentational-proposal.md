---
pdm_version: "0.1"
id: dam-section-field-logical-presentational-proposal-2026-12-25
name: Prime, Section, and Field — Three Proposed Changes
slug: dam-section-field-logical-presentational-proposal-2026-12-25
type: design.dialogue
status: draft
created_at: 2026-12-25
updated_at: 2026-12-25
owners:
  - period-labs
relations:
  - type: related_to
    target: dam-core-spec
  - type: informed_by
    target: dam-section-field-boundary
    evidence: "Section and Field are compared again with printed menus."
  - type: informed_by
    target: dam-model-completion-review-2026-09-12
    evidence: "Finding 5 asked what kind of scope a Field is."
---

# Prime, Section, and Field — Three Proposed Changes

**Status: draft for Owner review.** Not submitted to the repository. Nothing
here is normative.

## Decision requested

Accept, change, or reject each of these:

1. **Struct.** Drop the invariant that a Prime is self-sufficient, and state
   how to choose a Prime when both sides depend on each other.
2. **Section and Field.** Describe them as two sides of one unit: Section is
   the logical side, Field the presentational side. In HTML, the section
   contains its Fields.
3. **Leading, main, trailing.** Add these to the Core as the positions within
   a Section.

The first has the clearest case. The third has the least evidence.

## 1. Struct: Prime need not stand alone

**Now.** §2 says that an Affix is not self-sufficient without its Prime, and
that a Prime is. §3 sorts two members into Stack when both are
self-sufficient, and Struct when one depends on the other. It gives no
result when each depends on the other.

**Problem.** Some Primes do not stand alone. In 800円, the number is not a
price without 円. In a product card, the photo and the name each need the
other.

**Proposed wording**

> An Affix's content is not a specific communicative unit in isolation from
> its Prime. A Prime may also depend on its Affix. When dependence runs both
> ways, the Prime is what the pair is there to convey, and the Affix names,
> explains, measures, or compares it. Members that are alike form a Stack.
>
> **Alike** means having the same role, so that the members could change
> places and the composition would still hold. It does not mean the same type
> of content.

**Evidence.** Six pairs from printed matter, read by the Owner. Names and
figures below are invented stand-ins; the relations are those of the sources.

| Pair | Reading |
|---|---|
| Large product photo / name plate on it | Struct, photo is Prime |
| Price list / sample photos of some items | Struct, list is Prime |
| MINT COOLER / ミントクーラー | Struct, the proper name is Prime; the other gives its reading |
| 2,000円 struck out / 1,800円 | Struct, the new price is Prime |
| Two options to choose between | Stack |
| 800 / 円 | Struct, the number is Prime |

- The first two pairs are both photo and text, and they face opposite ways.
  The plate names the product shown. The sample photos illustrate the items
  listed.
- Two items on a list can change places. The old and new price cannot: one
  is there to be compared with the other. They look alike and are not alike in
  role.
- The third pair is an example of what §6 holds as unresolved: a Japanese and
  an English title. Asking which is the proper name settles this instance. It
  does not settle every such title.
- The rule against visual weight as a primary criterion stays.

**Weakness.** What a pair is there to convey remains a judgment. The change of
places is a test proposed by the AI after the six pairs were read, and has not
been tried on new ones. The AI also chose the pairs, and gave its reading
before the Owner answered.

**Relation to pull request #2** (branch `exp/dam-v0.1-engine`).

- Struct is binary by origin. It came from the question of what to call a
  two-part structure such as a title and its text. The Struct decision in #2
  (2026-08-17) uses the same name for a set of parts that are transformed
  together. That is a separate concept. This proposal does not decide its name.
- "Alike members form a Stack" has a precedent in #2. Its hypothesis of
  2026-08-18 defines Stack as repetition of the same or the same-shaped unit,
  and describes Struct as a relation between two different terms.

## 2. Section and Field are two sides of one unit

**Now.** Section groups one or more Fields. Field is a scope of consistent
presentation rules.

**Proposed wording**

> **Section** and **Field** are the logical and the presentational side of the
> same unit. A Section is one subject. Subjects nest, and a small subject may
> have no heading. A Field is the area of the surface that the subject takes.
>
> **Projection example.** In HTML the two become separate elements, and the
> section contains its Field. A section may hold more than one Field when one
> subject is shown on several areas, and a Struct may then span them.

DAM does not decide what a subject is. That still comes from upstream. The
Core's phrase "grouping one or more Fields" then describes the projection, not
the relation itself.

**Evidence**

- In one list, most items share a price, and a few sit on a different ground
  with prices of their own. The Owner reads two small subjects under one
  heading. Neither has a heading of its own.
- A photo and its description were placed in different Fields, while they
  form one Struct.
- One spread can be read as a single Field holding two subjects, or as two
  Fields, one a page. The Owner finds the second easier for paged work, and it
  keeps one Field to a subject.
- The Core's Wikipedia finding is a harder case: sections there carry no
  visual scope of their own. Under this wording such a section still takes an
  area, with no treatment that sets it apart.

**Ground is a sign, not proof.** Of four sheets first recorded as having a
change of ground, two had none. The color belonged to photographs and their
frames.

**Weakness.** Earlier definitions of Field failed when tested: 5 of 10 matches,
then 0 of 4. This one came after those tests and has not been tested. What
bounds a Field is still open.

## 3. Add leading, main, trailing

> **Main** is the core of a Section. There is exactly one. **Leading** and
> **trailing** are its edges in reading order. They are one kind, and either
> may be absent.

- The Core says what a heading over a Stack is not: it is in no Struct with
  any one member. It does not say what it is. Here it is leading.
- Position is separate from relation. A note at the foot of a sheet can be
  trailing by position and an Affix by relation.
- The words mean order in the flow, never left or right.

**Weakness.** Almost anything has a beginning, a middle, and an end, so a good
fit proves little. An HTML implementation could write all eight of its section
types this way, but the same people designed both. The Owner judges that the
terms can enter the Core now. They should be revised if a subject turns up with
two mains, or with an edge and no main.

## Not proposed

Border as the boundary of a Field, interlude as a kind of Section, rhythm as
the work of an Ornament, and any renaming of Core terms. These stay in the
record, outside this repository.

## Prior research

The nearest work found is
[Document Structure](https://aclanthology.org/J03-2003/) (2003) for separating
logical structure from layout, and
[AI2D-RST](https://arxiv.org/abs/1912.03879) for annotating grouping and
relations separately and measuring agreement. Rhetorical Structure Theory
also has one unequal pair and one equal relation, but it separates the pair by
importance, not dependence. The search was short, and no books were read.

## Next test

Take whole elements from new menus by a fixed random rule. Offer Stack and
Struct among the answers, and seal the predictions first. Test the wording in
this proposal on them, and record any misses beside the change.

## Limits

- The sources are mostly Japanese printed menus, chosen for variety and not
  sampled.
- One Owner gave all the readings.
- Under the Owner decision of 2026-12-11, no source image, name, or project
  sample is included. The sources and the record of the discussion are held
  outside this repository, so a reader cannot check the readings from this file.
