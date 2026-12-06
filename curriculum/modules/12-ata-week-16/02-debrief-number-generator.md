---
repo: ata-week-16
activity: LambdaExpressions/NumberGenerator
concepts: [C87, C88, C89, C75, C48, C49, C50, C51, C25, C08, C09]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — LambdaExpressions/NumberGenerator
**Source:** ata-week-16 / LambdaExpressions/NumberGenerator · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [12](00-module.md)

## What you built
`Supplier<Integer> numberGenerator = () -> random.nextInt(500);` passed to `populateNumbers`, which calls
`numberGenerator.get()` five times.

## Why it was designed this way
[ADDED] `Supplier` is the "no input, one output" shape. It's the simplest functional interface and shows that a lambda is
just an object with one method.

## What to notice
- The lambda captures `random` (created once). Creating `new Random()` inside the lambda also works, but it's wasteful.
- `populateNumbers` doesn't know or care where numbers come from. A test can pass `() -> 7` and get deterministic output.

## Where people get stuck
- Calling `numberGenerator` as if it were a method (`numberGenerator()`) instead of `numberGenerator.get()`.

## Flags in the source
- Stale TODO comments above finished code.

## Connects forward
Module 13's IceCreamParlor Phase 4 passes a `Supplier<Ingredient>` (`() -> ingredients.poll()`).
