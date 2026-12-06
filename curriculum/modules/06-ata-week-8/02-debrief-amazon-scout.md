---
repo: ata-week-8
activity: GroupActivity/AmazonScout
concepts: [C10, C33, C40, C43, C44, C45, C61]
gap_types: [Contextual, Tradeoff]
status: draft
---

# Debrief — GroupActivity/AmazonScout
**Source:** ata-week-8 / GroupActivity/AmazonScout · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [06](00-module.md)

## What you built
`NavigationStep.reverseNavigationStep(step)` (left ↔ right, straight stays straight), backed by the enum's static
`NAVIGATION_TO_REVERSE_NAVIGATION` map, and `RoundTripGenerator`, which returns the outbound route, a turn-around
(`NavigationStep.turnAround()`), then the reversed steps in reverse order.

## Why it was designed this way
[ADDED] The rule for reversing belongs with the constants it's about ([enums](../../concepts/enums.md)). Here it's a static
lookup table on the enum. An instance method (`step.reverse()`) or a constructor field would work just as well, and is
worth discussing as an alternative.

## What to notice
- A return trip needs two reversals: the **order** of steps and the **direction** of each turn.
- `generateRoundTrip_emptyNavigationList_turnsAround`: even an empty route gets the turn-around. "tolerate U-turn in either
  direction".
- Don't mutate the input list. Build a new one.

## Where people get stuck
- Reversing order but not turns, or the reverse.
- `Collections.reverse` on the caller's list.

## Flags in the source
- None found.

## Connects forward
Reversal with a stack is formalized in module 09 ([stacks-and-queues](../../concepts/stacks-and-queues.md)).
