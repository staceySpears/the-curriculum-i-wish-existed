---
repo: intro-activity-for-loops
activity: Main
concepts: [C110, C23]
gap_types: [Tradeoff, Debugging]
status: draft
---

# Debrief — Main
**Source:** intro-activity-for-loops / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F07](00-module.md)

## What you built
Counting loops, a syntax fix, and four accumulator patterns over an array: print/filter, product, max, filter-to-new-array.

## Why it was designed this way
[ADDED] Product and max are chosen because their accumulators have non-obvious starting values (1, and the first
element), and the hints call that out. Filtering into a new array previews the fixed-size problem F13 and F17 solve
properly.

## What to notice
- Accumulator initial values: sum 0, product 1, max `numbers[0]` (not 0, in case every value is negative).
- For-each is enough when you don't need the index.
- `int[] numbers = {…}` is the literal syntax that exercise 4 fixes.

## Where people get stuck
- Product starting at 0.
- Max starting at 0 (wrong for all-negative arrays, even though this data is positive).
- Hard-coded filter size that doesn't match the data, leaving trailing zeros.

## Flags in the source
None. External links (geeksforgeeks, YouTube) in comments are your own notes.

## Connects forward
F08 runs the same patterns as an assessment. ATA 10/18 puzzles are these patterns with smarter bookkeeping.
