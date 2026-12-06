---
repo: datastruct-activity-creating-classes
activity: Dice, Main
concepts: [C19, C119]
gap_types: [Definitional, Contextual]
status: draft
---

# Debrief — Dice, Main
**Source:** datastruct-activity-creating-classes / Dice, Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F14](00-module.md)

## What you built
A `Dice` class that rolls two dice and reports the total, plus simulations of 1000 rolls with and without re-rolling 1s.

## Why it was designed this way
[ADDED] It's a minimal object with state that changes, so `roll()` means something only *on an instance*. `Main` is told
not to change `main`, so you must put logic in methods, which is the shape every later program takes.

## What to notice
- Fields are per-object. Two `Dice` objects roll independently.
- "Re-roll while either is 1" is a `while` (or `do-while`) inside the 1000-iteration `for`.
- One `Random` field reused, not a `new Random()` per roll.

## Where people get stuck
- Making fields `static`, so every dice object shares values.
- `nextInt(6)` returning 0–5 (needs `+ 1`).

## Flags in the source
- Missing word in a comment.

## Connects forward
F15 adds private fields and rules ([encapsulation](../../concepts/encapsulation.md)). F19 infers a class purely from tests.
