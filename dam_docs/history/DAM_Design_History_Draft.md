# Design Abstraction Model - Design History (Draft)

> Working discussion log. This document captures the evolution of ideas
> and design decisions rather than a finalized specification.

## Initial Goal

-   Abstract web design independently from HTML/CSS.
-   Build a model that AI and humans can share.
-   Eventually automate semantic HTML classing from design comps.

## Major Direction

The model gradually shifted from "HTML abstraction" to an intermediate
representation of design.

Conceptual flow:

Design → Design Abstraction Model (DAM) → HTML / CSS / Native UI / Other
implementations

## Struct

The longest-running discussion centered on the missing abstraction below
common UI components.

Repeated examples:

-   Image + Caption
-   Title + Description
-   Subtitle + Title
-   Japanese Title + English Title
-   Company + Information
-   Content + CTA

Observation:

These are different content types but share the same relationship.

Important conclusions:

-   Struct is not a component.
-   Struct is not defined by HTML elements.
-   Struct expresses a relationship between Prime and Affix.
-   The recurring pattern is more important than the concrete content.

The wording evolved from "smallest unit" toward "relationship
structure".

## Prime / Affix

Many candidate names were explored.

Prime and Affix were retained because they express roles rather than
concrete meanings.

Examples:

Image → Prime Caption → Affix

Title → Prime Description → Affix

Product → Prime Price → Affix

## Stack

Originally considered as a wrapper.

Later conclusion:

Stack is not an element.

The same HTML element may or may not participate in a Stack.

Therefore Stack represents repetition / continuation as a relationship
rather than a node.

## Field

Field originated as a practical design concept.

Original intent:

A visual design area used to limit where visual presentation rules
apply.

Later discussions temporarily leaned toward "cognitive area", but the
simpler interpretation better matched the original intent.

Field mainly groups visual presentation.

## Section

Section remained distinct from Field.

Working distinction:

Section - document / semantic grouping - may own large background or
section-level presentation

Field - visual presentation area inside a Section

## Content

Content was introduced during discussion but later questioned.

Current direction:

Content should probably remain an implementation wrapper rather than a
mandatory DAM concept.

## Ornament

Visual elements that are not primary semantic content.

Potential HTML implementations include aside or aria-hidden elements.

## CSS

DAM classes should act as an API.

Layer concept:

DAM → Base CSS → Site Base CSS → Site Decoration CSS → CSS Library

Site Base CSS hides framework-specific implementation.

Site Decoration converts presentation meaning into concrete styles.

Examples include color, shape, spacing, shadow and motion.

## Relationship-oriented thinking

A major realization:

Design changes primarily because of relationships.

Examples:

Title + Description

Image + Caption

Product + Price

The styling is determined by the relationship, not by isolated element
names.

This became one of the central ideas of DAM.

## HTML

DAM does not replace HTML.

HTML keeps document semantics.

DAM describes design relationships.

The same DAM structure may map to different HTML depending on context.

## AI

Long-term vision:

Design → DAM → HTML / CSS

Existing HTML → DAM → Better HTML

This opens the possibility of analyzers, linters, refactoring and
automatic class generation.

## Planned documents

-   README
-   Specification
-   Vocabulary
-   Roadmap
-   Pattern Reference
-   Human Guide
-   AI Specification

## Planned tooling

-   DAM Analyzer
-   DAM Linter
-   DAM Refactor
-   DAM Compiler

## Current open questions

-   Final top-level terminology (Space / Section hierarchy)
-   Formal definition of Struct
-   Formal definition of Stack
-   Representation of relationships in the internal model
-   Metadata format for DAM-enabled documents
