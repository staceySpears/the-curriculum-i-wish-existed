---
repo: datastruct-activity-dynamic-arrays
activity: Main
concepts: [C28, C32]
gap_types: [Definitional, Tradeoff]
status: draft
---

# Debrief — Main
**Source:** datastruct-activity-dynamic-arrays / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F17](00-module.md)

## What you built
Eight `ArrayList` operations: create/add, size, get, count, set, sort, and convert to/from arrays.

## Why it was designed this way
[ADDED] It maps one-to-one onto the array operations you already know, so the new part is the API and the fact that size
can change. Conversions exist because older APIs (and `split`) still use arrays.

## What to notice
- `size()` (method) vs array `length` (field) vs String `length()` (method). Three spellings of one idea.
- `"Cake".equals(food)` (constant first) can't throw on a `null` element.
- `toArray(new String[0])` returns a correctly typed array. `Arrays.asList` returns a **fixed-size** view, so wrap it in
  `new ArrayList<>(…)` to make it growable.

## Where people get stuck
- Raw `ArrayList` without `<String>`.
- Expecting `Arrays.asList(...)` to support `add`.

## Flags in the source
- Ex4 comment mismatch.

## Connects forward
F18 builds a list from user input. ATA 03 ItineraryList wraps a `List` inside a class. ATA 08 builds a linked list from
scratch.
