---
repo: ata-code-puzzles-set-one
activity: BreadthFirstSearch/CountingIslands
concepts: [C94, C93, C97, C98, C99, C100, C101, C102, C30, C31]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — BreadthFirstSearch/CountingIslands
**Source:** ata-code-puzzles-set-one / BreadthFirstSearch/CountingIslands · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [10](00-module.md)

## What you built
`countIslands()`: the number of connected groups of land cells in an `int[][]`.

## Why it was designed this way
[ADDED] Connected components: scan every cell, and each time you find unvisited land, count one island and flood-fill
(BFS) everything connected to it so you don't count it again.

## What to notice
- `Direction` has **8** directions, so diagonal land cells join the same island. Check which neighbors the tests expect
  (the `threeIslandMap`/`fiveIslandMap` counts depend on it).
- Bounds check before indexing: `0 <= r < height`, `0 <= c < width`.
- Each cell is visited once in total, so the whole thing is O(rows × cols), even though BFS runs many times.

## Where people get stuck
- Mixing up `width`/`height` with `map.length`/`map[0].length` (rows vs columns).
- Counting at dequeue time instead of when a *new* flood fill starts.

## Flags in the source
- Stub (flag 43).

## Connects forward
The same scan-plus-flood-fill pattern appears in any grid problem: region counts, paint fill.
