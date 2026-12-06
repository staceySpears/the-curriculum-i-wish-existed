---
repo: ata-code-puzzles-set-one
activity: ExpandingWindow/MinimumWindow
concepts: [C94, C93, C97, C98, C99, C100, C101, C102, C30, C31]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — ExpandingWindow/MinimumWindow
**Source:** ata-code-puzzles-set-one / ExpandingWindow/MinimumWindow · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [10](00-module.md)

## What you built
`minimumWindowSubstring(s, t)`: the shortest substring of `s` that contains every character of `t` (with multiplicity).

## Why it was designed this way
[ADDED] The harder half of the window pattern: expand until the window is *valid*, then shrink while it *stays* valid,
recording the minimum. It's the mirror image of KRepeatingElements.

## What to notice
- `need` map from `t`; `have` counts in the window; a `formed` counter tracks how many distinct characters are fully
  satisfied, so validity is an O(1) check.
- Return `""` when no window exists.

## Where people get stuck
- Re-checking validity by comparing whole maps on every step: correct, but O(n·|alphabet|).

## Flags in the source
- Stub (flag 43).

## Connects forward
Module 18's sliding-window problems.
