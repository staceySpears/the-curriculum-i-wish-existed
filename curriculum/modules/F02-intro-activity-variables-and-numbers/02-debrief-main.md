---
repo: intro-activity-variables-and-numbers
activity: Main
concepts: [C108]
gap_types: [Definitional, Debugging]
status: draft
---

# Debrief — Main
**Source:** intro-activity-variables-and-numbers / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F02](00-module.md)

## What you built
Nine small expressions and variables whose printed output matches a given list.

## Why it was designed this way
[ADDED] Each exercise isolates one rule: literals, division, precedence, declaration, `double`, mixed arithmetic,
negative results, naming. The expected-output block at the bottom is the spec. Matching it exactly trains the habit
the tests in F13+ will enforce.

## What to notice
- `6 / 3` prints `2` (int). `int * double` is a `double` (`25.5`).
- Parentheses change evaluation order, not just readability.
- Names like `numPets` document themselves. `x` doesn't.

## Where people get stuck
- Declaring the same variable name twice in `main` ("variable already defined").
- `double result = a * b` where both are `int`. Fine here, but division would truncate.

## Flags in the source
- "an double" typo. No effect.

## Connects forward
F04's temperature converter fails if you forget int-vs-double division. ATA 02 KenzieMath tests integer overflow
(Module 02 local lesson).
