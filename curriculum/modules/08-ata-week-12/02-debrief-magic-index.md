---
repo: ata-week-12
activity: Recursion/Countdown → MagicIndex
concepts: [C47, C93, C95, C96, C25, C32]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — Recursion/Countdown → MagicIndex
**Source:** ata-week-12 / Recursion/Countdown → MagicIndex · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [08](00-module.md)

## What you built
A recursive search for an index `i` where `list.get(i) == i` in a sorted list of distinct integers.

## Why it was designed this way
[ADDED] A linear scan works and is O(n). The point is to notice that *sorted* and *distinct* let you throw away half the
list each step, as in [binary search](01-pre-binary-search.md). Recursion is the natural way to express "search the
half that's left".

## What to notice
- At `mid`: if `list.get(mid) == mid`, done. If `list.get(mid) > mid`, every index to the right also has value > index
  (distinct integers grow by at least 1 per step), so search left. Otherwise search right.
- The recursive helper needs `start` and `end` parameters. The public method's signature only takes the list, which is the
  standard "public wrapper + private helper" pattern.
- Base case: `start > end` → `-1`. The empty-list test hits it immediately.

## Where people get stuck
- Creating sublists (`list.subList`) and losing the original indices. Compare values to **original** indices.
- Off-by-one in `mid ± 1`, causing infinite recursion on two-element ranges.

## Flags in the source
- Javadoc typo "is a an index" (flag 31). README lists this as a separate activity (flag 4).
- Checked in as `return -1;` (flag 39).

## Connects forward
[big-o](../../concepts/big-o.md): O(log n) vs O(n) is the first complexity comparison you can feel. Module 10's
problem-solving framework formalises "brute force first, then use the constraints".
