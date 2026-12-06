---
repo: ata-week-4
activity: Comparable/UserPageVisit
concepts: [C25, C26, C27, C28, C23, C24, C106, C11, C18]
gap_types: [Definitional, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — Comparable/UserPageVisit
**Source:** ata-week-4 / Comparable/UserPageVisit · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [03](00-module.md)

## What you built
`UserPageVisit.compareTo` (userId, then page) and `UserPageVisitGrouper.groupUserPageVisits`, which returns a sorted copy so the
aggregator can merge adjacent equal visits.

## Why it was designed this way
[ADDED] It shows *why* natural order matters: once sorted, grouping is one linear pass (sorting as preprocessing, C106).

## What to notice
- The tests check sign and **consistency with `equals`** (`compareTo_…_resultMatchesResultOfCallingEquals`).
- `groupUserPageVisits_visitsThatNeedToBeSorted_inputListIsNotModified`: copy, then sort.
- Compare ids with `Integer.compare`/`String.compareTo`, not subtraction.

## Where people get stuck
- Sorting the input list in place.
- Forgetting the tie-breaker on page, so equal userIds with different pages compare as 0.

## Flags in the source
- None found.

## Connects forward
Sort-then-group returns in module 17 (`groupingBy`) and module 18 (greedy puzzles).
