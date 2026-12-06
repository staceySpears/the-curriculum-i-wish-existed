---
repo: intro-assessment-programming-logic
activity: Main
concepts: [C110, C23, C109]
gap_types: [Debugging]
status: draft
---

# Debrief — Main
**Source:** intro-assessment-programming-logic / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F08](00-module.md)

## What you built
Seven computations over one array: max, min, sum, average, evens, odds, multiples of 8.

## Why it was designed this way
[ADDED] It's an assessment of composition. Each part is a pattern from F07. The "list of …" parts expose the fixed-size
array limitation before you have a tool for it, which motivates F13 (count-then-copy) and F17 (`ArrayList`).

## What to notice
- Average: `(double) sum / numbers.length`. Casting after the division is too late.
- Odd test: `n % 2 != 0` is safer than `== 1`, which fails for negative numbers (`-3 % 2 == -1`).
- `Arrays.toString(int[])` prints an array. It doesn't accept a single `int` (the compile error in your notes).

## Where people get stuck
- Trying to append to an `int[]`.
- Integer average.
- Using `% 2 == 1` for odds with negative data.

## Flags in the source
- Learner notes in comments.

## Connects forward
F13 Exercise Three gives the count-then-copy technique a name. F17 introduces lists. ATA 17 does all of this in one line
each with streams.
