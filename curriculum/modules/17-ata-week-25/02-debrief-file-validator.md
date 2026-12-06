---
repo: ata-week-25
activity: Streams/FileValidator
concepts: [C52, C53, C54, C55, C48, C27, C29, C76]
gap_types: [Conceptual bridge, Procedural]
status: draft
---

# Debrief — Streams/FileValidator
**Source:** ata-week-25 / Streams/FileValidator · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [17](00-module.md)

## What you built
`validateFilesStream()`: `files.stream()` → `.map(String::toLowerCase)` → `.filter(f -> !f.contains("draft"))` →
`.filter(f -> !f.startsWith("."))` → `.sorted()` → `.collect(Collectors.toList())`, one helper per stage.

## Why it was designed this way
[ADDED] The loop version sits right above, so you can compare the two line for line. Splitting each stage into a method that
takes and returns a `Stream` shows that intermediate operations compose.

## What to notice
- Order matters: lowercasing first lets the draft filter match `"draft"` regardless of case. The loop version filters
  `"_Draft"` *before* lowercasing, so the two versions aren't checking the same thing.
- The loop version's `sortList` sorts **in place** and returns nothing. `sorted()` returns a new stream, and the source
  list is untouched.
- Nothing runs until `collect`. Put a `peek(System.out::println)` between stages to watch the laziness.

## Where people get stuck
- Reusing a stream after collecting it: `IllegalStateException: stream has already been operated upon`.

## Flags in the source
- None in this activity.

## Connects forward
[streams](../../concepts/streams.md); ListProcessing below.
