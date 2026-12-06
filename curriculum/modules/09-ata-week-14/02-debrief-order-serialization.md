---
repo: ata-week-14
activity: Serialization/Order
concepts: [C77, C78, C79, C80, C81, C15, C16, C56, C69, C70, C57, C31, C97, C39]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — Serialization/Order
**Source:** ata-week-14 / Serialization/Order · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [09](00-module.md)

## What you built
`toJSON(Order)` and `toOrder(String)` with a shared static Jackson `ObjectMapper`, wrapping Jackson's checked exceptions in
`OrderSerializationException`.

## Why it was designed this way
[ADDED] Serialization is how objects cross every boundary: HTTP bodies, DynamoDB attributes, Lambda events. Wrapping the
checked exception keeps Jackson out of every caller's `throws` clause.

## What to notice
- One `ObjectMapper` (`private static final`). It's thread-safe once configured and expensive to build.
- `new OrderSerializationException(jpe.getMessage(), jpe)` passes the cause, so the stack trace survives.
- `toJSON_failsToWrite_throwsException`: an object that refers to itself makes Jackson recurse until it fails. Jackson
  reports it as `JsonMappingException` (a `JsonProcessingException`) rather than an uncaught `StackOverflowError`.
- `toOrder_missingTotalCost_returnsOrder`: missing JSON fields are fine and leave the field at its default.

## Where people get stuck
- Jackson needs a no-arg constructor plus getters/setters (or annotations). Without them, deserialization fails.
- Catching `Exception` instead of `JsonProcessingException` hides real bugs.

## Flags in the source
- Stale `// TODO: implement` above both finished methods.

## Connects forward
Spring Boot does this automatically for `@RequestBody`/`ResponseEntity` in module 13
([spring-boot](../../concepts/spring-boot.md)).
