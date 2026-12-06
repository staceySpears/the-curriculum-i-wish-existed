---
repo: ata-code-puzzles-set-one
activity: BreadthFirstSearch/WordSearch
concepts: [C94, C93, C97, C98, C99, C100, C101, C102, C30, C31]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — BreadthFirstSearch/WordSearch
**Source:** ata-code-puzzles-set-one / BreadthFirstSearch/WordSearch · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [10](00-module.md)

## What you built
`calculateWordCounts()`: how many times each target word appears in the letter grid.

## Why it was designed this way
[ADDED] It reuses the shared `Coordinate`/`Direction` model. A word search is a straight line from a start cell in one of
8 directions, so this is a direction walk rather than a true BFS, despite the package name.

## What to notice
- For each cell, for each direction, for each word: step `word.length()` cells and compare. Stop early on a mismatch or
  when you leave the grid.
- The return type is `Map<String, Long>`; words with zero matches still need an entry (`noMatches_returns0Count`).
- Palindromic words (abracadabra) can be counted twice from opposite ends. Check what the expected counts assume.

## Where people get stuck
- Forgetting diagonals, or walking off the grid without a bounds check.

## Flags in the source
- Stub (flag 43).

## Connects forward
`Map<String, Long>` is exactly what `Collectors.groupingBy(…, counting())` produces in module 17
([streams](../../concepts/streams.md)).
