---
repo: ata-week-8
activity: Statics/Fulfillment
concepts: [C10, C33, C40, C43, C44, C45, C61]
gap_types: [Contextual, Tradeoff]
status: draft
---

# Debrief — Statics/Fulfillment
**Source:** ata-week-8 / Statics/Fulfillment · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [06](00-module.md)

## What you built
A `public static validateBoxDimensions` that throws `DimensionValueException` for oversized boxes, called from the `Box` constructor.

## Why it was designed this way
[ADDED] Validation that doesn't depend on an instance can be static, so you can check dimensions *before* constructing a box.

## What to notice
- Two of five tests are introspection (`…validateBoxDimensionsStatic`, `…Public`): the modifiers are the requirement
  ([test-types](../../concepts/test-types.md)).
- A constructor that validates and throws guarantees no invalid `Box` ever exists.
- Limits belong in `static final` constants, not inline magic numbers.

## Where people get stuck
- The method works but isn't `static` or `public`, so introspection fails.

## Flags in the source
- None found.

## Connects forward
Guard clauses in constructors recur in every model class (P3–CAP).
