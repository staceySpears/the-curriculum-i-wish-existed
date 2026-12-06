---
repo: design-assessment-oop
activity: Note, StickyNote, Priority, Main
concepts: [C33, C36, C113, C28]
gap_types: [Definitional, Contextual]
status: draft
---

# Debrief — Note, StickyNote, Priority, Main
**Source:** design-assessment-oop / Note, StickyNote, Priority, Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F21](00-module.md)

## What you built
A `Priority` enum, a `Note` base class and `StickyNote` subclass with overridden `toString`, and static helpers that add,
peel (deactivate), and filter notes.

## Why it was designed this way
[ADDED] The enum makes priority type-safe. The subclass shows that overriding changes what printing shows. The filter
helpers check you handle empty and no-match inputs.

## What to notice
- `StickyNote.toString()` can call `super.toString()` and add the status, which reuses the parent's format.
- Filters build a *new* list and leave the original alone.
- Returning `new ArrayList<>()` for no matches lets callers loop without null checks.

## Where people get stuck
- `toString` output not matching the test's expected lines (the test splits by newline).
- Comparing `Priority` via `toString()` instead of `==`.

## Flags in the source
- Empty README.

## Connects forward
ATA 03 adds `Comparable` to sort such objects. ATA 17 does the filtering with streams.
