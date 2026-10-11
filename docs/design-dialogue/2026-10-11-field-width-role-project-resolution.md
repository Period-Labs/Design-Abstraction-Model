---
pdm_version: "0.1"
id: dam-field-width-role-project-resolution-2026-10-11
name: Field Width Role and Project Resolution
slug: dam-field-width-role-project-resolution-2026-10-11
type: design.dialogue
status: proposed
created_at: 2026-10-11
updated_at: 2026-10-11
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

# Field Width Role and Project Resolution

## Status and boundary

**Proposal / real project evidence, not an amendment to accepted Core.**

The existing DAM Core already defines Field as a scope for consistent presentation rules, while concrete width and layout remain downstream of the relational Core. The accepted 2026-10-03 Intent / Expression / Realization model makes room for Context, Constraints, an Expression Specification, and target-dependent Realization. This proposal introduces no new mandatory Core concept and does not reinterpret a Field as a width-bearing box.

## Observed case: Fanika, 2026-10-11

In `ELYSION-Co/fanika`, the source uses:
- A common content max-width of 1080 CSS px.
- A Creator child management shell max-width of 1180 CSS px.
- A public profile content column max-width of 1120 CSS px.
- A post creation/list working area max-width of **960 CSS px in QA** (`qa/yano-feedback-20261009`); the separately integrated older post-form layout retains **980 CSS px in Integration** (`integration/ui-recovery-20261007`). These are project/branch context differences, not DAM Core values.

The available evidence does **not** establish that these numbers were obtained from viewing angle, vision thresholds, Full HD, or an ergonomics study. Values are provisional existing implementation facts, not normative dimensional choices.

The project adopts a role-to-value translation so that revising a pixel value does not require reclassifying the DAM Field. A separate code-adjacent implementation record is maintained in `fanika/docs/implementation/field-width-role-resolution-20261011.md`.

## Question

Can Field size be operationally explained as `Field presentation need + Context / Constraint -> Width Role -> project profile value -> target implementation`, without migrating CSS units, viewing geometry, or device taxonomy into DAM Core?

## Proposed operational model

The following is **example notation**, not a canonical schema:

```yaml
field:
  presentation_role: management-content
context:
  projection: screen
  usage: personal
  input_mode: pointer
  handling: unknown
  geometry: responsive-viewport
intent: null  # Observed CSS does not establish any intention.
expression:
  width_role: wide  # Proposed FANIKA project convention, not a DAM Core value.
  width_behavior: fluid-with-maximum
realization:
  profile: fanika
  target: html-css
  role_resolution:
    wide: 1180px
```

Here, `wide` identifies a **role/quality of the intended expression**, not the physical width itself. The project chooses the numeric mapping. The profile may change `wide` from 1180 to a later reviewed size without changing the Field relation.

The above dimensions are **orthogonal**:
- `projection`: screen / print / spatial, etc.
- `usage`: personal / shared / public, where useful.
- `input_mode`: touch / pointer / keyboard, where useful (potentially multiple modes).
- `handling`: handheld / fixed / other, only if supported by context evidence; it is not an input method.
- `geometry`: actual available viewport/container dimensions, orientation and restrictions.

Examples such as `@projection screen`, `@personal-device-screen`, `@handheld-device-screen`, and `@mobile-device-screen` must not automatically be treated as a mutually exclusive four-way enumeration or as a strict single-inheritance chain. Multiple attributes can hold simultaneously. They are also not sufficient alone to determine a width; the Field's content and Intent matter.

## Separation of responsibilities

| Concern | Proposed owner |
| --- | --- |
| Field as a presentation-rule scope | DAM relational Core (already accepted) |
| Intent, Context, Constraint and expression relationships | Accepted DAM Intent–Expression–Realization framing |
| Optional Width Role name and its applicability | Expression/profile convention, project-defined |
| Numeric max-width and breakpoint resolution | Project design profile / target realization |
| CSS grid, viewport measurement, gutters, cascades and selectors | HTML/CSS adapter and theme implementation |
| Human optical/perceptual/physical derivation | Optional project-level investigation, not required for this case |

`full-bleed` is better treated as an expression/geometry mode (escape the content column) than as an arbitrary large max-width. A reading column and a management dashboard may have different roles even on the same device.

## Alternative and risks

Simply replacing 1180px with 1080px would conflate classification and value selection; it may change accepted layout without a reason. Conversely, keeping arbitrary per-page numbers without roles makes cross-screen consistency untraceable.

The initial FANIKA tokens currently mix a relative width adjective (`standard`, `wide`) with screen/purpose labels (`profile`, `workspace`). These do not yet demonstrate a reusable, medium-independent width-role taxonomy. Until supported by actual content and context evidence, treat them as *project-local token identifiers*, not fixed universal Expression values or a validated role-to-width algorithm.

A risk of role naming is overgeneralizing a project-specific width into an apparently universal standard. The mapping must record provenance, status (observed, provisional, reviewed), and affected scopes. Do not invent an Intent to justify inherited CSS. If a role is not clearly classifiable, record it as unclassified and collect evidence.

## Proposed outcome and acceptance criteria

For now, treat this as a **projection/profile pattern proposal**. No change to `docs/design-abstraction-model-spec.md` is requested.

Before any canonical DAM extension:
1. Validate that at least one real case needs a reusable invariant beyond the accepted model, not merely a new project profile.
2. Show actual same-role and different-role Fields across multiple projects or target media.
3. Check that role mapping explains the cases without encoding a numeric CSS value or hard-coding a device taxonomy into DAM Core.
4. Review in a Design Dialogue and record an explicit accepted/rejected outcome; do not silently upgrade this proposed document.

The Fanika migration is a real-world test of the separation, not proof of the new numerical values. The independently documented model audit is in `docs/design-dialogue/audits/2026-10-11-fanika-field-width-role-model-audit.md`; its source/model verdict is conditional and its final acceptance gate remains open pending E2E/visual evidence.
