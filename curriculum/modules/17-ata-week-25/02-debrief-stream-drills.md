---
repo: ata-week-25
activity: Streams/Drills
concepts: [C52, C53, C54, C55, C48, C27, C29, C76]
gap_types: [Conceptual bridge, Procedural]
status: draft
---

# Debrief — Streams/Drills
**Source:** ata-week-25 / Streams/Drills · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [17](00-module.md)

## What you built
Five drill sets: loop-to-stream conversions, stream operations, collectors, Optional handling, and the classic
Trader/Transaction questions.

## Why it was designed this way
[ADDED] Repetition. Each drill isolates one operation (`distinct`, `limit`, `flatMap`, `groupingBy`, `reduce`, `findAny`…)
so you learn the vocabulary before combining it.

## What to notice
- `ConvertToStreamsDrills` is complete; the others are mostly stubs (see flags). Treat them as an unattempted workbook.
- `groupingBy(classifier, downstream)`: the downstream collector (`counting()`, `averagingInt`, `mapping`) is where most
  "how do I…" answers live.
- "Print out the name of a dish that is vegetarian. If there is no vegetarian dish, do nothing." →
  `filter(...).findAny().ifPresent(...)`. It's a stream that ends in an Optional.

## Where people get stuck
- `map` vs `flatMap`: use `flatMap` when each element becomes a *stream* of things.
- Comparing `Integer`s with `==` inside lambdas.

## Flags in the source
- Stubs in `StreamDrills`, `TransactionQuestions`, `OptionalDrills`, `CollectingDrills` (flag 47).

## Connects forward
Module 19's caching code and the capstone use these pipelines in service code.
