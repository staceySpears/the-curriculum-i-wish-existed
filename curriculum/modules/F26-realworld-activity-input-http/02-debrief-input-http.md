---
repo: realworld-activity-input-http
activity: ActivityDTO, Main
concepts: [C114, C56, C69, C111]
gap_types: [Definitional, Contextual, Debugging]
status: draft
---

# Debrief — ActivityDTO, Main
**Source:** realworld-activity-input-http / ActivityDTO, Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F26](00-module.md)

## What you built
A small API client: overloaded URL builders, a GET with status checking, Jackson mapping into `ActivityDTO`, and
formatted output with a "no activity" path.

## Why it was designed this way
[ADDED] Each step is a separate method so each can be tested without the others, including without the network
(`canMapActivity` parses a fixed JSON string).

## What to notice
- `if (statusCode == 200) … else return String.format("GET request failed: %d status code received", statusCode);`
  Check the status before parsing.
- Overloads share a name because they do the same job with different inputs ([methods](../../concepts/methods.md)).
- The DTO mirrors the JSON exactly. Your program's own concept of an "activity" could differ.

## Where people get stuck
- Query strings with `?` vs `&` in the wrong place.
- Jackson failing on unknown or missing fields.
- Network down → fall back to the saved JSON.

## Flags in the source
- External API availability.

## Connects forward
F27 adds a typed list and a PUT. ATA 09 Serialization and ATA 13 API design build on the DTO idea.
