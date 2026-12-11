---
pdm_version: "0.1"
id: dam-member-list-intent-expression-2026-12-11
name: Member-Manager Member List — Intent / Expression Decisions
slug: dam-member-list-intent-expression-2026-12-11
type: design.dialogue
status: active
created_at: 2026-12-11
updated_at: 2026-12-11
owners:
  - period-labs
relations:
  - type: informed_by
    target: dam-core-spec
  - type: informed_by
    target: dam-intent-expression-realization-model-2026-10-03
  - type: informed_by
    target: dam-cross-layer-responsibility
---

# Member-Manager Member List — Intent / Expression Decisions

## Context

`Period-Inc/Member-Manager` Work Order `member-list-foundation-20261211`
(Issue #8) builds a schema-driven, bitemporal member registry whose rows are
shown in two consumers: a read-only **Member Directory** and the private
spreadsheet-like **Member Workbook** (P0, PR #4). The Work Order assigns
design discussion, design vocabulary and expression policy to DAM, and keeps
data meaning, value resolution and technical integration in Member-Manager.

This record contains **no member data**. Examples are synthetic.

Boundary held throughout (DAM spec §4/§5, Codes §12):

```text
Member-Manager (data meaning)        DAM (this record)                 Member-Manager (realization)
schema field, lifecycle state,  →   Intent → Expression Spec     →   Site Manner tokens → CSS / Tabulator
format-policy resolved value                                         (resources/css/site-manner.css)
```

The Format Engine returns **values plus a trace** (which policy/revision/
record produced a display name). It never returns markup or style. Expression
choices below therefore start from already-meaningful values (§5.1).

## Decisions

### D1 — Membership state: meaning carried by text, mark is redundant

- **Intent:** a reader must tell current from not-current members, including
  under colour-vision differences, print and screen readers.
- **Expression:** the localized state label is always present as text; a
  small leading mark adds a redundant active/inactive cue. Colour is never the
  sole carrier (Observer/Sensor relativity, §4).
- **Realization (Member-Manager):** `.mm-state--active|inactive` mapped through
  `--mm-state-*-mark` tokens. Visual tokens are Site Manner, not DAM vocabulary.

### D2 — "Unknown" is a distinct expression from "empty"

- **Intent:** the registry refuses to guess dates; a legacy membership with no
  recorded start is *unknown*, which is a different fact from *no value*.
- **Expression:** unknown renders as an explicit localized word in a muted,
  de-emphasised register; empty renders as nothing. They must remain
  perceptually distinguishable.
- **Open:** whether "unknown vs absent" deserves a named DAM pattern. Recorded
  as a candidate, not canonicalized (§9: possibly a *new pattern*).

### D3 — Display name as Prime, authored original as Affix

- **Intent:** show the person's permitted, preferred form; keep the authored
  original reachable without competing with it.
- **Expression:** the resolved display name is the Prime of the cell; the
  original form (only when it differs) is an Affix available on demand
  (tooltip / secondary disclosure), not a second column.
- **Ambiguity (§6):** when the display form is an *explicit* author-provided
  variant (e.g. a business name), the two forms are arguably co-equal
  representations rather than Prime + Affix. Left **unclassified/ambiguous**;
  the current realization treats the resolved form as Prime.

### D4 — Bidirectional text is isolated, never transformed

- **Intent:** names in RTL scripts (Arabic, Hebrew) must render correctly inside
  LTR tables without altering the stored Unicode value.
- **Expression:** each name value is an isolated bidi run with automatic
  direction; alignment follows the logical start edge.
- **Realization:** `<bdi dir="auto">`, `text-align: start`. Values are inserted as
  text, never HTML.

### D5 — Two time axes in history are expressed as two separate columns

- **Intent:** distinguish *when it was true* (valid time) from *when it was
  recorded* (transaction time); a correction must be visible as such.
- **Expression:** history rows show an "effective" period and a "recorded"
  period side by side; superseded records remain visible but are expressed as
  withdrawn (struck through, with an explanatory label), not removed.
- **Open:** a two-dimensional timeline visualization was considered and
  deferred; the table form is the minimal faithful expression.

### D6 — Row selection opens a complementary region, not a page

- **Intent:** inspect one record's history without losing list context.
- **Expression:** a complementary region beside the list (Stack of records +
  one focused record), keyboard reachable; on narrow surfaces the same Intent
  may be expressed by stacking (responsive change preserving Intent, §4).

### D7 — Workbook Presentation and Label stay independent (reaffirmed)

- **Intent:** a user's colour choice is personal expression; a Label is an
  explicit semantic statement. Neither implies the other.
- **Expression:** suggestions may be offered after a colour choice, but no
  meaning is inferred from appearance; existing user choices are preserved
  as-is when the Workbook moves to the canonical List contract.

## Non-decisions / follow-up

- No broad skin redesign (excluded by the Work Order).
- Pattern candidates for later cycles: "unknown vs absent" (D2), "authored
  original as Affix" (D3 ambiguity), "dual-time history row" (D5).
- Member-Manager follow-up issues track formatter coverage (addresses, phones,
  currency, units) and design-system refinement; DAM is not a dependency of
  canonical data or query engines.
