---
repo: ata-code-puzzles-set-two
activity: SlidingWindow/DistinctElements
concepts: [C105, C103, C104, C106, C93, C94, C27, C30]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — SlidingWindow/DistinctElements
**Source:** ata-code-puzzles-set-two / SlidingWindow/DistinctElements · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [18](00-module.md)

## What you built
A `HashMap<Integer, Integer>` of counts for the first `k` elements, then for each step remove the outgoing element (deleting
it from the map when its count hits 0) and add the incoming one. `map.size()` is the distinct count.

## Why it was designed this way
[ADDED] Recounting each window is O(n·k). Updating the counts as the window slides is O(n).

## What to notice
- The map's *size* is the answer only if zero-count keys are removed (`removeElemFromMap`).
- Number of windows: `n - k + 1`. The loop bound `j <= input.size() - k` gets it right.

## Where people get stuck
- Forgetting to remove keys at count 0, so the size never shrinks.

## Flags in the source
- "subset" wording, `CodCite` typo (flag 37).

## Connects forward
[window-techniques](../../concepts/window-techniques.md).
