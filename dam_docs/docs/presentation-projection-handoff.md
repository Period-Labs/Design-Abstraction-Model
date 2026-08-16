# BMI Presentation Projection Handoff Draft

## Purpose

Define the input boundary between Business Model Insight / Web Renewal Intelligence (BMI/WRI) and Design Abstraction Model (DAM) for proposal presentations.

BMI/WRI determines **what should be communicated** and preserves provenance. DAM determines **how that meaning is visually expressed**.

The intended chain is:

`BMI/WRI Proposal → Presentation Projection → DAM → target-specific renderer → PPTX/PDF/Web/etc.`

## Contract ownership

The machine-readable producer contract is owned by the BMI repository:

`Period-Labs/Business-Model-Insight/definitions/presentation-projection.schema.json`

DAM consumes the declared schema version. DAM SHOULD NOT maintain a divergent copy as another source of truth.

## BMI/WRI responsibility

A Presentation Projection may provide:

- project / Proposal identity and revision;
- ordered communication pages or units;
- stable content-block identities;
- Proposal Claim identity when the Proposal has claim-level structure;
- semantic roles such as context, problem, proposal, metric, value, scope, and conclusion;
- text or structured values;
- communication priority/emphasis hints;
- source trace references;
- Commercial run identity and current values;
- freshness information.

A Claim-level block is an independently meaningful communication assertion or proposed measure. DAM may group, split visually, emphasize, compare, or sequence such blocks, but should preserve their semantic identity/provenance when possible.

These inputs describe communication meaning and priority, not visual implementation.

## DAM responsibility

DAM maps the semantic Projection into its own visual abstraction vocabulary and value judgments.

Depending on target and content, DAM may decide to use concepts such as:

- Section;
- Field;
- Struct;
- Prime / Affix;
- Stack;
- Ornament;
- later DAM structures or patterns.

The producer MUST NOT choose those structures on DAM's behalf.

DAM also owns decisions such as:

- visual hierarchy;
- grouping of Claim blocks;
- layout and geometry;
- typography;
- spacing;
- decoration;
- target-specific composition;
- mapping to slide, page, HTML, print, or other renderer representations.

## Non-goals

The BMI Presentation Projection is not:

- a slide-layout schema;
- a PowerPoint object model;
- a PDF description language;
- a DAM AST;
- HTML;
- CSS;
- a request for fixed pixel placement.

## Acceptance principle

A DAM consumer should be able to transform the same semantic Projection into multiple visually different but semantically equivalent artifacts without requiring BMI/WRI to change its Proposal state.

Conversely, a material Proposal, Proposal Claim, or Commercial revision should cause BMI/WRI to produce a new Projection revision before DAM treats a downstream artifact as current.

## First reference case

The first contract acceptance case is the Aoi Buyou Golden Reference Fixture in Business Model Insight.

Its three-page Projection contains Claim-level communication blocks for:

1. current state / objective and preservation of teacher-led sales;
2. online reserved-seat sales, unified sales management, teacher sales performance, and SNS/Web purchase flow;
3. 40-year asset value, scope, Commercial metrics, Revenue Share scenario, and conclusion.

The Projection deliberately contains no `Field`, `Struct`, `Prime`, `Affix`, `Stack`, or `Ornament` instructions. Selecting those is a DAM concern.
