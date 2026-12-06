---
repo: ata-week-12
activity: Recursion/Countdown
concepts: [C47, C93, C95, C96, C25, C32]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — Recursion/Countdown
**Source:** ata-week-12 / Recursion/Countdown · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [08](00-module.md)

## What you built
`countDown(3)` → `"3210"`, using no loop.

## Why it was designed this way
[ADDED] The smallest recursion that still produces a visible result. The output string *is* the call stack unwinding, so
you can see the order of operations.

## What to notice
- Base case: `target == 0` returns `"0"`. Recursive case: `target + countDown(target - 1)`.
- The order inside the concatenation decides the output. `countDown(target - 1) + target` gives `"0123"`. Try both.
- `countDown(-1)` never reaches the base case and ends in `StackOverflowError`. The tests only cover 12 and 0. A guard
  (`target <= 0`) is the defensive version.

## Where people get stuck
- Printing instead of returning. The method must *build and return* the string.
- Forgetting `return` on the recursive line, so the result is computed and discarded.

## Flags in the source
- Checked in as the placeholder `return Integer.toString(target);` (flag 39).

## Connects forward
The same "do one step, recurse on the rest" shape drives LinkedList below and BFS's queue-based alternative in module 10
([grids-and-bfs](../../concepts/grids-and-bfs.md)).
