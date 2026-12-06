---
repo: ata-week-4
activity: StringBuilder/ATAStringBuilder
concepts: [C25, C26, C27, C28, C23, C24, C106, C11, C18]
gap_types: [Definitional, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — StringBuilder/ATAStringBuilder
**Source:** ata-week-4 / StringBuilder/ATAStringBuilder · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [03](00-module.md)

## What you built
A mutable character sequence with `length`, `append`, `insert`, `charAt`, then `setCharAt`, `deleteCharAt`, `append(Object)`,
`insert(int, String)`, and `substring`, with bounds checks that throw like the real `StringBuilder`.

## Why it was designed this way
[ADDED] Building it yourself answers *why* `StringBuilder` exists (`String` is immutable) and *how* growable sequences work.
See [dynamic array internals](01-pre-dynamic-array-internals.md).

## What to notice
- Valid insert offsets are `0..length()`; valid `charAt` indexes are `0..length()-1`. The tests probe both edges
  (`insertChar_indexLength_addsToEnd`, `charAt_indexTooLarge_throwsException`).
- `append(null)` appends the four characters `"null"`, like the JDK (`append_nullString_nullAppended`).
- `substring_startLargerThanEnd_throwsException`: validate the relationship between arguments, not just each one.

## Where people get stuck
- Off-by-one bounds.
- Returning `void` instead of `this` from mutators (the API is chainable).

## Flags in the source
- README task description copied from SubscribeAndSave.

## Connects forward
Module 08's hand-rolled `LinkedList` is the same exercise for linked storage.
