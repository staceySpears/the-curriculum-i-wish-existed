---
repo: ata-week-12
activity: Recursion/LinkedList
concepts: [C47, C93, C95, C96, C25, C32]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — Recursion/LinkedList
**Source:** ata-week-12 / Recursion/LinkedList · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [08](00-module.md)

## What you built
Recursive `sum`, `reverse`, `size`, `contains`, `max`, `hashCode`, and `equals` on a hand-rolled singly-linked list of
`Double`s.

## Why it was designed this way
[ADDED] A linked list is a recursive definition (empty, or node + list), so recursive code over it mirrors the data. Doing
`equals`/`hashCode` recursively also re-tests module 05's contract on a structure you wrote yourself.

## What to notice
- Each method is a public entry point that calls `helper(head)`. Base case `node == null` returns the identity value: 0
  for `size`/`sum`, `false` for `contains`, `null` for `max` of an empty list (the test `max_emptyList_returnsNull`).
- `reverse` returns a **new** list (Javadoc: "a new reverse order list"). Building it with `addFirst` while you walk forward
  is the simplest correct approach. Rewiring the existing nodes changes the original list.
- `equals` walks two nodes in step: both null → true; one null → false; data differ → false; else recurse. The
  `differentLengthLists` test catches implementations that stop when *either* runs out.
- `hashCode` must agree with `equals`: combine `data.hashCode()` with the rest, e.g. `31 * rest + data.hashCode()`.
- `Double` comparisons: tests use `DoubleUtils.assertDoubleEquals` with a tolerance. Use `.equals`, not `==`, on boxed
  `Double`s.

## Where people get stuck
- Mutating `this.head` inside a helper (see flags). A query method must not change the list.
- Returning `0.0` from `max` on an empty list. The test expects `null`.
- `get(n)` inside a loop: O(n) per call, O(n²) total. The Javadoc warns about this.

## Flags in the source
- The checked-in learner code assigns `this.head = head` in both helpers, so `sum()` empties the list, and `reverse` returns
  an empty list. Five methods still throw `UnsupportedOperationException` (flag 39). Left as-is per the no-modify rule.

## Connects forward
Module 09 uses `LinkedList` as the JDK's `Queue` implementation. Module 10's `Node<T>` generalises this node to graphs
([stacks-and-queues](../../concepts/stacks-and-queues.md), [grids-and-bfs](../../concepts/grids-and-bfs.md)).
