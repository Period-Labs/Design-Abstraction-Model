---
pdm_version: "0.1"
id: dam-fanika-field-width-role-model-audit-2026-10-11
name: Fanika Field Width Role — Design Model Audit
slug: dam-fanika-field-width-role-model-audit-2026-10-11
type: analysis.audit
status: in_progress
created_at: 2026-10-11
updated_at: 2026-10-11
owners:
  - period-labs
relations:
  - type: audits
    target: dam-field-width-role-project-resolution-2026-10-11
  - type: informed_by
    target: dam-core-spec
  - type: informed_by
    target: dam-intent-expression-realization-model-2026-10-03
  - type: informed_by
    target: dam-cross-layer-responsibility
---

# Fanika Field Width Role — Design Model Audit (2026-10-11)

## Executive outcome

**Source/model audit: CONFORMANT WITH QUALIFICATIONS. Final model-acceptance gate: HOLD pending runtime evidence.**

The Fanika Width Role refactor does **not** demonstrate a missing DAM Core invariant. Existing DAM's Field scope and Intent–Expression–Realization boundary already accommodate a project-owned mapping from presentation roles to CSS widths. No Core change is warranted on the observed evidence.

The refactor does **not** prove that 1080, 1180, 1120, 960, or 980 CSS px is the optimal value, that numbers can be computed from device categories, or that the proposed four role names are universal. The DAM proposal remains **proposed** and PR #4 remains **Draft**.

This is a completed **source/model review**, not completion of Issue #5's final gate: Test2 deployment SHA, browser before/after evidence, and owner visual acceptance were not available to this review. These must remain separate.

## Audited evidence

- DAM Core specification: https://github.com/Period-Labs/Design-Abstraction-Model/blob/main/docs/design-abstraction-model-spec.md (Field §1, Intent/Expression/Realization §4, non-responsibility §5, projection §§8–9)
- Accepted 2026-10-03 model: https://github.com/Period-Labs/Design-Abstraction-Model/blob/main/docs/design-dialogue/2026-10-03-intent-expression-realization-model.md
- Cross-layer responsibility: https://github.com/Period-Labs/Design-Abstraction-Model/blob/main/docs/design-dialogue/model-completion/2026-09-12-cross-layer-responsibility-design-dialogue.md
- FANIKA QA PR #292: https://github.com/ELYSION-Co/fanika/pull/292, merged to `qa/yano-feedback-20261009` as `8cdc658d0b963cec190640f79568ebe78cc5e131`
- FANIKA Integration PR #294: https://github.com/ELYSION-Co/fanika/pull/294, merged to `integration/ui-recovery-20261007` as `1e6792aeac1a3eeb6993cecb1370001f7989eee7`
- QA workflow: https://github.com/ELYSION-Co/fanika/actions/runs/38105563554 — `Playwright Smoke Tests`, completed/success for PR head
- Integration workflow: https://github.com/ELYSION-Co/fanika/actions/runs/38105657268 — `Playwright Smoke Tests`, completed/success for PR head
- QA implementation record: https://github.com/ELYSION-Co/fanika/blob/qa/yano-feedback-20261009/docs/implementation/field-width-role-resolution-20261011.md
- Integration implementation record: https://github.com/ELYSION-Co/fanika/blob/integration/ui-recovery-20261007/docs/implementation/field-width-role-resolution-20261011.md
- Proposed dialogue (under audit): https://github.com/Period-Labs/Design-Abstraction-Model/pull/4
- Final acceptance gate: https://github.com/Period-Labs/Design-Abstraction-Model/issues/5

## Examination and disposition

| Check | Evidence / assessment | Disposition |
| --- | --- | --- |
| Field remains a scope, not a rectangular-width definition | No changes to `dam-core-spec` and the proposed role applies downstream of Field | **PASS** |
| Separation of relation, Intent, Expression, and Realization | Role mapping and CSS pixel sizes belong to project Realization, not DAM relational Core | **PASS** |
| Context classification is not a rigid four-way hierarchy | Proposal treats projection, use, input, handling, and geometry as independent dimensions. An earlier `interaction: handheld` example was a category mistake; corrected to distinguish `input_mode` and `handling` | **PASS after proposal correction** |
| Do not invent an Intent from inherited CSS | Original proposal included `intent: preserve-overview` without observational evidence, contrary to accepted DAM `MUST NOT invent Intent`. Corrected to `intent: null` | **PASS after proposal correction** |
| Numeric dimensions stay in project profile | Root CSS: standard=1080, wide=1180, profile=1120, workspace=960 (QA), workspace=980 (Integration). These are not DAM constants | **PASS** |
| No accidental meaning change from width-only implementation | CSS selectors/breakpoints and the 100vw cover rule are intended to remain unchanged; observed PR diffs and source-contract assertions support this | **SOURCE-ONLY PASS; browser HOLD** |
| Full-bleed distinguished from maximum-content-width | Public-profile cover continues to use 100vw breakout while profile content uses max-width token | **PASS at source level** |
| Role taxonomy is generic and stable | `standard`/`wide` are relative presentation qualifiers; `profile`/`workspace` name site surface/use. They are not one orthogonal, demonstrated cross-target taxonomy | **PROVISIONAL — not accepted Core vocabulary** |
| Context/Intent uniquely determine the value | No demonstrated rule maps the device taxonomy or Field role to a single correct number; QA/Integration use 960 vs 980 for workspace | **NOT ESTABLISHED** |
| Runtime style resolution and perceptual outcome | Source loader enqueues `fanika-ui-foundation.css` after `site-layout`; feature styles include fallback values. However computed styles, actual parent constraints, observed overflow and viewport comparisons are unavailable | **HOLD — E2E** |
| Cross-project requirement for DAM Core extension | Only one application project demonstrated, with two branches of the same implementation; no independent non-screen counterexample breaking existing invariants | **NO CORE EXTENSION** |

## Source-level implementation observations

1. QA CSS Foundation declares `--fanika-width-standard: 1080px`, `--fanika-width-wide: 1180px`, `--fanika-width-profile: 1120px`, `--fanika-width-workspace: 960px`. Integration declares the same except `workspace: 980px`. `--fanika-ui-content-max` is a backward compatibility alias for the standard role.
2. The Creator child shell selects `var(--fanika-width-wide)` under the existing `body:has(.fanika-creator-child-heading)` condition. This is contextual **implementation selection**, not a DAM-recognized device class.
3. Public profile content references `var(--fanika-width-profile, 1120px)`. The large cover remains `width:100vw` with viewport breakout. The full-bleed condition is therefore a separate expression/layout mode.
4. Post creation and listing use `var(--fanika-width-workspace, 960px)` in QA. Integration retains `980px` and does not add the newer QA archive container. This difference is a **known branch feature divergence**, not evidence for different DAM relations.
5. CSS fallback numbers exist in feature styles to render when foundation is absent. This means there are multiple textual numeric occurrences, but their declared intent is compatibility, not separately owned project parameters. Source review cannot establish runtime load order or overridden computed style; verify on Test2.
6. The original PR-head workflows succeeded, but this is not proof of a full Test2 browser run or the merged-commit CI. The final gate must capture deployment SHA independently.

## Findings requiring follow-up (no Core amendment)

**M1 — Wrong/unproven Intent in candidate example (corrected).** The `preserve-overview` Intent was not observable from inherited width values. Candidate dialogue now uses `intent: null`; future audit must not infer business intent from CSS alone.

**M2 — Cross-axis context mistake (corrected).** The term `handheld` describes how a device is handled, not an input modality like touch/pointer/keyboard. Candidate dialogue now separates `handling` and `input_mode`. These are optional context attributes, not universal enumerations.

**M3 — Role taxonomy is mixed (open).** `standard/wide` are relative width qualities, `profile/workspace` are screen purposes. Keep as Fanika-local token IDs while testing whether a reusable Width Role represents an independently identifiable expression rather than a renamed CSS value. Do not promote to DAM vocabulary without evidence.

**M4 — Source/render gap (open).** The legacy Astra parent widths, `:has()` scope, multiple CSS precedence layers, variable fallback, and cover 100vw are sensitive to the actual DOM. Validate computed width, margin, horizontal scroll and fullscreen cover. A CI source-contract PASS is not runtime observation.

**M5 — Width-size decision unproven (open).** The prior 1080/1180 discrepancy and the QA 960 vs Integration 980 discrepancy have *not* been resolved with empirical design criteria. Evidence sufficient to choose a revised numeric width must be collected and recorded in the Fanika project, not asserted by DAM.

## Decision / final gate

- **Current source/model verdict:** existing DAM relational Core is sufficient; keep the Field Width Role mapping as a *proposed project/profile convention*.
- **DAM Core change:** **NO**. No new fundamental invariant established.
- **Candidate dialogue PR #4:** remain **Draft** until final gate and review. Do not mark its proposed outcome `accepted`.
- **Issue #5:** remain **open** until Test2 observations and review of naming/classification evidence.
- **Trigger for reopening DAM Core:** a concrete, independently observed case that violates an existing DAM invariant and cannot be represented with optional Expression Specification / project Realization (not mere dissatisfaction with a numeric width).
- **For `#fanika-ui-e2e`:** record browser evidence for 390/768/1280/1920 CSS px, scope and Actor, deployment SHA, screenshots, computed max-width, full-bleed, overflow, and owner assessment. Return any discrepancy to Fanika CSS implementation; don't alter the DAM model to conceal it.

The audit deliberately distinguishes a **model architecture review** from **a delivered visual design** and does not equate passed CI with perceptual acceptance.
