---
repo: intro-activity-arrays
activity: Main
concepts: [C23]
gap_types: [Definitional]
status: draft
---

# Debrief — Main
**Source:** intro-activity-arrays / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F05](00-module.md)

## What you built
Array reads by index, a manual sum, a new `colors` array, and an update in place.

## Why it was designed this way
[ADDED] It introduces arrays without loops so that indexing and `length` are the only new ideas. The manual sum is
intentionally tedious. F07 replaces it with a loop.

## What to notice
- Indices start at 0. The last is `length - 1`.
- `length` is a field (no parentheses). For Strings it's `length()`.
- `displayArray` exists because `println(array)` prints a memory address.

## Where people get stuck
- `arr[arr.length]` → `ArrayIndexOutOfBoundsException`.
- Hard-coding the last index.

## Flags in the source
None.

## Connects forward
F07/F08 loop over arrays. F13 modifies them in place and filters into new arrays. F17 replaces them with `ArrayList`
when size changes.
