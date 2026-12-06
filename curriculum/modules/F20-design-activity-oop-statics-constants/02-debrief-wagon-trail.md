---
repo: design-activity-oop-statics-constants
activity: Traveler, Hunter, Doctor, Wagon, Main
concepts: [C36, C37, C44, C28]
gap_types: [Definitional, Contextual, Conceptual bridge]
status: draft
---

# Debrief — Traveler, Hunter, Doctor, Wagon, Main
**Source:** design-activity-oop-statics-constants / Traveler, Hunter, Doctor, Wagon, Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F20](00-module.md)

## What you built
A `Traveler` base class with `Hunter` and `Doctor` subclasses, a `Wagon` that holds and manages travelers, and a
day-by-day simulation driven by named constants.

## Why it was designed this way
[ADDED] Part One runs the simulation with plain travelers. Part Two adds specialists, which you *should* be able to add
without rewriting the loop. The provided design casts instead. Noticing that is the most valuable thing in this module.

## What to notice
- `super(name)` in each subclass constructor reuses `Traveler`'s setup.
- Constants make the rules readable and tunable: `day % HUNT_DAYS == 0` beats `day % 4 == 0`.
- `Wagon` **has** travelers (composition). It doesn't extend a list.

## Where people get stuck
- `ClassCastException` from casting a plain `Traveler` to `Hunter` without an `instanceof` check.
- A static field where per-traveler state belongs.
- Missing the Part Two TODOs (use the IDE's TODO window as the comment says).

## Flags in the source
- Non-final "constants" and PascalCase method names.

## Connects forward
F21 overrides `toString` in a subclass. ATA 04 VisitorLogs and ShoppingAdvisor ask for polymorphism explicitly. ATA 06
Statics covers static design in depth.
