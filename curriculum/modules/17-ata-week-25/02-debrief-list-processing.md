---
repo: ata-week-25
activity: Streams/ListProcessing
concepts: [C52, C53, C54, C55, C48, C27, C29, C76]
gap_types: [Conceptual bridge, Procedural]
status: draft
---

# Debrief — Streams/ListProcessing
**Source:** ata-week-25 / Streams/ListProcessing · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [17](00-module.md)

## What you built
`filterDocs`, `filterJava`, and `sortAndSubmitAll` as single stream pipelines, each guarded with
`Optional.ofNullable(source).orElse(Collections.emptyList())`.

## Why it was designed this way
[ADDED] Three terminal operations in one class: `collect(toList())`, `collect(toSet())`, and `forEach` for side effects.

## What to notice
- `filterJava` uses `WordUtils::capitalize` (Apache Commons Text) as a method reference.
- `sortAndSubmitAll` uses `forEach` after `sorted()`. On a sequential stream that preserves order; on a parallel stream
  you'd need `forEachOrdered`.
- The `filterDocs` predicate is wrong (see flags). A correct version is
  `f -> f.endsWith(".txt") || f.endsWith(".md")`, and lowercasing first catches `README.MD`.
- `sortAndSubmitAll` lacks the null guard the other two have.

## Where people get stuck
- Treating `contains` as a pattern match. It's a plain substring test.

## Flags in the source
- `filterDocs` literal-string filter (flag 47).

## Connects forward
`Collectors` drills below.
