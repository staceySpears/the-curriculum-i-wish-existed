---
repo: ata-week-17
activity: APIDesign/VideoContentService
concepts: [C68, C67, C69, C82, C83, C79, C77, C78, C49]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — APIDesign/VideoContentService
**Source:** ata-week-17 / APIDesign/VideoContentService · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [13](00-module.md)

## What you built
Six Spring MVC endpoints for shows and episodes, using request DTOs in, `ResponseEntity<…Response>` out.

## Why it was designed this way
[ADDED] Episodes belong to seasons, which belong to shows, so the URL nests the same way:
`/show/{showId}/season/{seasonNumber}/episode/{episodeNumber}`. A mock repository keeps the focus on the HTTP contract.

## What to notice
- `@RequestMapping("/show")` at class level; each method adds its own suffix.
- Path variables *identify* the resource; the body *describes* it. In `addEpisode`, the path already says which show and
  season, so taking them from the body too means they can disagree (see flags). The fix is to bind them with
  `@PathVariable` and ignore or validate the body copy.
- Route order: `GET /show/all` and `GET /show/{showId}` coexist because Spring prefers the literal segment `all` over a
  variable. Worth knowing; even better to avoid by design (e.g. `GET /show` for the collection).
- Status codes: creating returns 200 here. REST convention for a create is 201 with a `Location` header.

## Where people get stuck
- Missing `@RequestBody` gives you an empty DTO. Missing `@PathVariable("name")` with a different parameter name gives a 500.

## Flags in the source
- Application Javadoc copied from "SNS MLP" (flag 7). Path/body mismatch and inconsistent `seasonNumber` type (flag 42).

## Connects forward
Module 14's KenzieChat and P4/LBC/capstone are full Spring Boot services ([rest-api-design](../../concepts/rest-api-design.md)).
