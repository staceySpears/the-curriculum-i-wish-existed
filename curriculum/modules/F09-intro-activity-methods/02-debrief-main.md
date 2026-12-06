---
repo: intro-activity-methods
activity: Main
concepts: [C111]
gap_types: [Definitional, Contextual]
status: draft
---

# Debrief — Main
**Source:** intro-activity-methods / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F09](00-module.md)

## What you built
Three static helpers (`displayArray`, `convertString`, `countLetter`) and katas that call them.

## Why it was designed this way
[ADDED] Earlier activities gave you `displayArray`. Now you write it, then *reuse* your own methods across katas. Using
something you wrote is what makes the reason for methods obvious.

## What to notice
- `displayArray`'s "no extra comma" is the classic fencepost problem: add the separator *between* items, not after each.
- `countLetter` lower-cases both sides once instead of checking two cases.
- `convertString` is `split(" ")`, wrapped in a name that says what it means.

## Where people get stuck
- Trailing comma in output.
- Comparing `char` with `String` (`'a'` vs `"a"`).
- Methods that print instead of return, so the katas can't use the result.

## Flags in the source
None (the repo has a committed `out/` build folder; see [git-and-workflow](../../concepts/git-and-workflow.md)).

## Connects forward
F10 is a whole assessment of small methods. F26 overloads methods. ATA classes are mostly well-named methods.
