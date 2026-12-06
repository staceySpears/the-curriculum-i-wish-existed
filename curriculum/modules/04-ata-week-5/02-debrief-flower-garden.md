---
repo: ata-week-5
activity: Inheritance/FlowerGarden
concepts: [C35, C36, C37, C38, C25, C10, C11, C18]
gap_types: [Contextual, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — Inheritance/FlowerGarden
**Source:** ata-week-5 / Inheritance/FlowerGarden · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [04](00-module.md)

## What you built
`equals`/`hashCode` for `Flower` and `SymbolicFlower` so that catalog search finds exact matches only, for both types.

## Why it was designed this way
[ADDED] `equals` across a hierarchy is a classic trap: a subclass adds a field (meaning/significance), and naive `instanceof`
checks make a `Flower` "equal" a `SymbolicFlower`.

## What to notice
- `equals_differentClass_isFalse` and `searchCatalog_symbolicFlowerLikeFlowerNotInCatalog_returnsFalse` require
  `getClass()` comparison ([equals-and-hashcode](../../concepts/equals-and-hashcode.md)).
- `equals_sameKindSameColorationDifferentPlanting_isFalse`: which fields count is a design decision the tests encode.
- `SymbolicFlower.equals` should call `super.equals` and then compare its own field.

## Where people get stuck
- Overriding `equals` without `hashCode`.
- Using `instanceof`, which breaks symmetry.

## Flags in the source
- README backtick (FlowerGarden command).

## Connects forward
Module 05 Cookies and module 08 LinkedList test the same contract; module 12 relies on it for cache keys.
