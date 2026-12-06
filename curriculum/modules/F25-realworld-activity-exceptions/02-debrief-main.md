---
repo: realworld-activity-exceptions
activity: Main
concepts: [C39, C40, C41, C43, C110, C115]
gap_types: [Definitional, Tradeoff, Assumed prerequisite]
status: draft
---

# Debrief — Main
**Source:** realworld-activity-exceptions / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F25](00-module.md)

## What you built
A menu loop that survives bad input: parsing with the right exception, validating with `IllegalArgumentException`, and a
custom checked exception for empty input, all caught inside a `do-while`.

## Why it was designed this way
[ADDED] It walks through the exception toolkit in order: catch one, discover which one is thrown, throw a built-in, define
your own. The loop shows *why* you catch: to re-prompt instead of crashing.

## What to notice
- `NumberFormatException` is unchecked. `CustomEmptyStringException extends Exception` is checked, so the compiler
  enforces `throws`/`catch` for it.
- The `catch` sits inside the loop, so one bad input costs one iteration, not the program.
- Order `catch` blocks from specific to general.

## Where people get stuck
- Compile errors in the test file before the custom class exists.
- `catch (Exception e)` swallowing everything, including bugs.

## Flags in the source
- Exception name mismatch in a comment.

## Connects forward
F28 repeats this with two custom exceptions. ATA 05 HandlingExceptions decides *which layer* catches.
