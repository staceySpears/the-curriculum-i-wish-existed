---
repo: ata-week-25
activity: Optionals/Publisher
concepts: [C52, C53, C54, C55, C48, C27, C29, C76]
gap_types: [Conceptual bridge, Procedural]
status: draft
---

# Debrief — Optionals/Publisher
**Source:** ata-week-25 / Optionals/Publisher · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [17](00-module.md)

## What you built
Phase 0: the nested null-check version (author → best-rated book → paperback → publisher). Later phases: the same logic
with `Optional`-returning methods.

## Why it was designed this way
[ADDED] Four calls that can each return nothing produce four levels of `if (x != null)`. With Optional it becomes one flat
chain:
`authorDao.findAuthorByName(name).flatMap(Author::getBestRatedBook).flatMap(Book::getPaperback).map(Printing::getPublisher)`.

## What to notice
- `flatMap` when the method already returns `Optional` (otherwise you get `Optional<Optional<…>>`); `map` when it returns
  a plain value.
- Both versions throw `IllegalArgumentException` for a null author name. Invalid *input* is still an exception; absent
  *data* is an empty Optional.
- Phase 0's tests (`…_returnsNull`) describe the null contract; the Optional phases change it to `Optional.empty()`.

## Where people get stuck
- `Optional.get()` inside the chain, which brings the null problem back as `NoSuchElementException`.

## Flags in the source
- The `optionals/` version is still `// Your code goes here` → `Optional.empty()` (flag 47).

## Connects forward
[optional-and-null](../../concepts/optional-and-null.md); module 19's `CacheClient.getValue` returns `Optional<String>`.
