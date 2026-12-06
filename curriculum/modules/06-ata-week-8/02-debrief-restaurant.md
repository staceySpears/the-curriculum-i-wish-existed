---
repo: ata-week-8
activity: Statics/Restaurant
concepts: [C10, C33, C40, C43, C44, C45, C61]
gap_types: [Contextual, Tradeoff]
status: draft
---

# Debrief — Statics/Restaurant
**Source:** ata-week-8 / Statics/Restaurant · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [06](00-module.md)

## What you built
`StringValidator`: a `final` class with a private constructor and static checks for a forbidden word and a maximum length.

## Why it was designed this way
[ADDED] It's the canonical [utility class](01-pre-utility-classes.md): stateless helpers, no instances.

## What to notice
- `private StringValidator() {}` stops the compiler adding a public default constructor.
- Boundaries: `greaterThanMaxLength_equalsToMaxLength_returns` (250 passes), and `containsForbiddenWord_containsWord_throwsException`
  (substring match, so "swordfish" fails too).
- Constants (`maxLength = 250`, `"fish"`) are locals here; `static final` fields would make them visible and reusable.

## Where people get stuck
- Off-by-one on the max length (`<` vs `<=`).

## Flags in the source
- None found.

## Connects forward
MazeRunner (module 10) uses the same "Private constructor, as all methods are static" pattern.
