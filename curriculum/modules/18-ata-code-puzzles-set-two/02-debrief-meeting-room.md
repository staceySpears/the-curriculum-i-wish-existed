---
repo: ata-code-puzzles-set-two
activity: Greedy/MeetingRoom
concepts: [C105, C103, C104, C106, C93, C94, C27, C30]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — Greedy/MeetingRoom
**Source:** ata-code-puzzles-set-two / Greedy/MeetingRoom · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [18](00-module.md)

## What you built
Sort meetings by **end** time; take each meeting whose start is ≥ the last taken end; count them.

## Why it was designed this way
[ADDED] Interval scheduling: the meeting that ends earliest leaves the most room for the rest. Sorting by start time or by
duration both have counterexamples. Try `[0,10], [1,2], [3,4]` sorted by start.

## What to notice
- `>=` lets a meeting start exactly when the previous one ends. Check what the test expects for touching intervals.
- `currentEndTime = 0` assumes no negative times.

## Where people get stuck
- Picking the wrong sort key, because "earliest start" feels natural.

## Flags in the source
- Sorts the caller's list in place. `// CodeCite: Zohra Q&A`.

## Connects forward
The same idea appears in calendar and room-booking features (the capstone's events).
