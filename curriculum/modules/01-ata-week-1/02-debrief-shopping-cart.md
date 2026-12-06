---
repo: ata-week-1
activity: ExecutingTests/ShoppingCart
concepts: [C01, C03, C04, C19, C20, C23, C43]
gap_types: [Procedural, Contextual]
status: draft
---

# Debrief — ExecutingTests/ShoppingCart
**Source:** ata-week-1 / ExecutingTests/ShoppingCart · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [01](00-module.md)

## What you built
A written test plan for `addItem` and `updateQuantity`, then the matching test methods in a console-driven test class.

## Why it was designed this way
[ADDED] Writing cases in prose first separates *what should happen* from *how to check it*. The naming and GIVEN/WHEN/THEN
format are the same ones the unit projects grade, so this is rehearsal for P2–P5.

## What to notice
- The method Javadoc **is** the spec: "at least one", "at least zero", "case-sensitive", "request fails, and false is
  returned". Every phrase is a test case.
- `updateQuantity(name, 0)` removes the item; that's a distinct postcondition from setting it to 5.
- `getItems()` returns an array built from a map, so order isn't guaranteed. Tests should look items up by name (the provided
  helper does), not by index.

## Where people get stuck
- Writing only happy-path cases.
- Descriptions that list method calls instead of state ("An empty ShoppingCart" is the expected GIVEN style).
- Forgetting the `false`-returning paths need their own tests: null name, empty name, quantity 0 for `addItem`, negative for
  `updateQuantity`, unknown item.

## Flags in the source
- README task description copied from WordAnalyzer; "RDE workflow" reference.

## Connects forward
Module 02 converts this style into real JUnit tests (`KenzieMath`), and module 14 applies the same planning to integration
tests ([test-types](../../concepts/test-types.md)).
