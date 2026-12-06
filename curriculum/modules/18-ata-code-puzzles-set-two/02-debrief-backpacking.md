---
repo: ata-code-puzzles-set-two
activity: Greedy/Backpacking
concepts: [C105, C103, C104, C106, C93, C94, C27, C30]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — Greedy/Backpacking
**Source:** ata-code-puzzles-set-two / Greedy/Backpacking · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [18](00-module.md)

## What you built
Sort snacks by weight ascending; take each one while it fits; return the count.

## Why it was designed this way
[ADDED] To maximise *how many* items fit, always take the lightest remaining one. Swapping any chosen item for a lighter
unchosen one never hurts, so lightest-first is optimal.

## What to notice
- The objective decides the sort key. If snacks had *values* and you maximised total value, lightest-first would be wrong.
  That's the 0/1 knapsack problem, which needs dynamic programming.
- `break` on the first snack that doesn't fit is correct only because the list is sorted: every later snack is heavier.
- O(n log n) for the sort, O(n) for the scan.

## Where people get stuck
- Sorting descending ("pack the big stuff first"). That's a different objective.

## Flags in the source
- Sorts the caller's list in place. `// CodeCite: Zohra Q&A`.

## Connects forward
[greedy](../../concepts/greedy.md).
