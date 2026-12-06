---
repo: ata-code-puzzles-set-two
activity: SlidingWindow/MinimumSumSubset
concepts: [C105, C103, C104, C106, C93, C94, C27, C30]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — SlidingWindow/MinimumSumSubset
**Source:** ata-code-puzzles-set-two / SlidingWindow/MinimumSumSubset · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [18](00-module.md)

## What you built
Sum the first `k`, then slide: subtract `input.get(right - k)`, add `input.get(right)`, and track the minimum.

## Why it was designed this way
[ADDED] The simplest fixed window: each step costs O(1) because consecutive windows share `k - 1` elements.

## What to notice
- Initialise `minSum` to the first window's sum, not `0` or `Integer.MAX_VALUE`. With negative numbers, `0` is wrong.
- Guard for `input.size() < k` in real code.

## Where people get stuck
- Off-by-one on the outgoing index (`right - k`).

## Flags in the source
- No guard for `size < k`; stale TODO.

## Connects forward
The same shape gives moving averages and rate limiting.
