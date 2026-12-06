---
repo: ata-week-16
activity: LambdaExpressions/ShippingHelper
concepts: [C87, C88, C89, C75, C48, C49, C50, C51, C25, C08, C09]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — LambdaExpressions/ShippingHelper
**Source:** ata-week-16 / LambdaExpressions/ShippingHelper · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [12](00-module.md)

## What you built
`orders.removeIf(order -> order.size() > 1)` on a copy of the input list.

## Why it was designed this way
[ADDED] `removeIf` takes a `Predicate` and solves the classic "remove while iterating" problem that throws
`ConcurrentModificationException` in a for-each loop.

## What to notice
- `new ArrayList<>(orderList)` first: the method returns a filtered copy and leaves the caller's list alone, the same
  courtesy as PalindromeChecker's "does not destroy input".
- The copy is shallow: the inner `List<Integer>` objects are shared.

## Where people get stuck
- Calling `removeIf` on `orderList` itself, which mutates the caller's data.

## Flags in the source
- None.

## Connects forward
`filter` in streams is the non-mutating version.
