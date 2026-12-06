---
repo: intro-activity-while-loops
activity: Main
concepts: [C110]
gap_types: [Debugging]
status: draft
---

# Debrief — Main
**Source:** intro-activity-while-loops / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F06](00-module.md)

## What you built
Ten counting loops, forwards and backwards, with steps and filters, plus a repaired infinite loop.

## Why it was designed this way
[ADDED] Repetition with variation: the same loop shape with a changed start, test, or step each time, until the shape is
automatic. Sharing one `index` variable forces you to reset it, which teaches that loop state persists.

## What to notice
- Backwards loops need `>=`/`>` and `--`/`-=`.
- The inclusive/exclusive end (`<= 20` vs `< 20`) is where off-by-one errors live.
- An infinite loop is almost always a missing or wrong progress step.

## Where people get stuck
- Forgetting `index = 0;` (or `= 20`) before a kata.
- Printing on separate lines when one line was asked for (`print` vs `println`).

## Flags in the source
- "include the number 9" → 19.

## Connects forward
F07 does the same with `for`. F18/F25 use input-driven `while`/`do-while` loops. ATA 10 BFS runs `while (!queue.isEmpty())`.
