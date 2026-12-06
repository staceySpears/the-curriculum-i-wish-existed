---
repo: ata-week-25
activity: Optionals/ProductInventory
concepts: [C52, C53, C54, C55, C48, C27, C29, C76]
gap_types: [Conceptual bridge, Procedural]
status: draft
---

# Debrief — Optionals/ProductInventory
**Source:** ata-week-25 / Optionals/ProductInventory · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [17](00-module.md)

## What you built
Validation and lookups over a mocked `ProductUtility`: `isProductReady(productID)` returns
`Optional.ofNullable(productUtility.isProductReady(productID))` after rejecting a null id. `findProductNames()` should
build a `Map<Integer, String>` of names, but it's commented out (see flags).

## Why it was designed this way
[ADDED] The utility can return `null` for any product. Optional at the boundary ("might be absent") lets callers decide
without null checks. The test "All products have null names" is the worst case.

## What to notice
- `Optional.ofNullable(x).orElseThrow(...)` used only for its side effect is a roundabout `if (x == null) throw ...`.
  `Objects.requireNonNull(x, msg)` says it directly. Optional is for *return values*.
- `Optional<Boolean>` has three states (true, false, unknown). That's the honest type when "not known" differs from
  "no".
- For `findProductNames`: `productIDs.stream().collect(toMap(id -> id, id -> name-or-default))`. Note that `toMap` throws on a
  `null` value, so map absent names to a placeholder or filter them out, as the tests require.

## Where people get stuck
- `Collectors.toMap` with null values: `NullPointerException`.

## Flags in the source
- `findProductNames` commented out, so the test doesn't compile. Discarded `orElseThrow` result (flag 47).

## Connects forward
Publisher below chains Optionals across several calls.
