---
repo: ata-code-puzzles-set-one
activity: ExpandingWindow/KRepeatingElements
concepts: [C94, C93, C97, C98, C99, C100, C101, C102, C30, C31]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — ExpandingWindow/KRepeatingElements
**Source:** ata-code-puzzles-set-one / ExpandingWindow/KRepeatingElements · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [10](00-module.md)

## What you built
`kRepeatingElements(s, k)`: the length of the longest substring meeting a repetition condition on `k`.

## Why it was designed this way
[ADDED] The expanding window: grow the right edge one character at a time; when the window breaks the rule, shrink the
left edge until it's valid again; track the best length. Each index enters and leaves once, so it's O(n).

## What to notice
- Keep a frequency map for the window; update it on every grow and every shrink.
- Settle the problem statement before you write code (see flags). The method returns an **int** length.

## Where people get stuck
- The wording. "Every character repeats at least k times" can't be solved with a plain window (shrinking doesn't
  restore validity), while "at most k" can. The single test is the tiebreaker: hand-trace it.

## Flags in the source
- Javadoc example `result = aaa` vs `int` return; the stated problem doesn't fit the stated technique (flag 34). Stub (flag 43).

## Connects forward
[window-techniques](../../concepts/window-techniques.md): module 18 adds the fixed-size sliding window.
