---
repo: realworld-assessment-input-output
activity: FruitDTO, FruitHttpClient, Main
concepts: [C114, C56, C69, C113]
gap_types: [Procedural, Debugging]
status: draft
---

# Debrief — FruitDTO, FruitHttpClient, Main
**Source:** realworld-assessment-input-output / FruitDTO, FruitHttpClient, Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F27](00-module.md)

## What you built
A complete fruit DTO with nested nutrition data, URL selection for three queries, a GET returning `List<FruitDTO>`, and a
PUT sending a serialized fruit.

## Why it was designed this way
[ADDED] It proves you can go both directions through Jackson and both directions over HTTP, which is the minimum needed
to talk to any REST API.

## What to notice
- `new TypeReference<List<FruitDTO>>() {}` works around type erasure for generic lists ([generics](../../concepts/generics.md)).
- PUT needs `Content-Type: application/json` and a body publisher (`BodyPublishers.ofString(json)`).
- Getters and setters are generated because Jackson needs them, which is the accepted encapsulation tradeoff for DTOs.

## Where people get stuck
- Leaving `abstract` on `FruitDTO`, so Jackson can't instantiate it.
- Nested `Nutritions` without getters and setters.

## Flags in the source
- Title-only README. External API.

## Connects forward
ATA 09 Serialization/Order wraps Jackson errors in a custom exception. ATA 13 Spring controllers do this mapping
automatically.
