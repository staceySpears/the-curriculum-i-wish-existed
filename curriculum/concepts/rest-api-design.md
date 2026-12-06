---
repo: ata-week-17 (APIDesign/VideoContentService); ata-week-20; ata-unit-four-project; ata-lbc-project; ata-unit-five-project; ata-capstone-project
activity: 13 VideoContentService; 14 *; 15; 16; 20; 21
concepts: [C68]
gap_types: [Definitional, Tradeoff, Contextual]
status: draft
---

# REST API design: resources, verbs, status codes, and where data goes
**Source:** ATA 13 APIDesign/VideoContentService (`ShowController`: "Create your endpoints here and add the necessary annotations") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Tradeoff, Contextual

## The problem it solves
A frontend, a mobile app, and other services all need to call your backend. Without conventions, every endpoint is a
surprise: is it `/getShow?id=1` or `/show/fetch/1`? Does "not found" come back as 200 with an error message or as 404?
**REST** conventions make an API predictable: resources are nouns in the URL, actions are HTTP methods, and outcomes are
status codes.

## Definition
- **Resource:** a noun with an identity: `/shows`, `/shows/{showId}`, `/shows/{showId}/seasons/{n}/episodes/{m}`.
  Nesting expresses ownership.
- **HTTP methods (verbs):**

| Method | Meaning | Body? | Idempotent? | Typical success |
|---|---|---|---|---|
| `GET` | read | no | yes | 200 |
| `POST` | create (server assigns id) / non-idempotent action | yes | no | **201 Created** (+ `Location` header) |
| `PUT` | replace the whole resource at a known id | yes | yes | 200 / 204 |
| `PATCH` | partial update | yes | not necessarily | 200 |
| `DELETE` | remove | no | yes | 204 |

- **Status codes:** `2xx` success. `400` bad input (failed validation), `401` not authenticated, `403` not allowed,
  `404` not found, `409` conflict (duplicate). `5xx` means the server's fault, which a client can't fix.
- **Where data goes:**
  - **Path** for identity (`/shows/42`).
  - **Query string** for optional filtering, sorting, and paging (`/shows?genre=drama&limit=20`).
  - **Body** (JSON) for the content of a create or update.
  - **Headers** for metadata (auth tokens, content type).
- **Idempotent:** doing it twice has the same effect as once. This matters because clients retry.
- **Request/response DTOs** keep the API contract separate from internal models. See [dtos-and-models](dtos-and-models.md).

## Mental model
URLs are **addresses of things**. Methods are **what you want to do to the thing at that address**. Status codes are the
**reply slip**: "done, here it is" (200), "made it, here's where" (201), "your request is wrong" (4xx), "we broke" (5xx).

## Minimal example
```text
POST   /books                 {"title":"Dune","author":"Herbert"}   → 201  Location: /books/b-17   {"id":"b-17",...}
GET    /books/b-17                                                  → 200  {"id":"b-17","title":"Dune",...}
GET    /books/b-99                                                  → 404
GET    /books?author=Herbert&limit=10                               → 200  [ ... ]   (empty list if none, still 200)
PUT    /books/b-17            {"title":"Dune","author":"F. Herbert"} → 200
DELETE /books/b-17                                                  → 204
POST   /books                 {"title":""}                          → 400  {"error":"title is required"}
```

## When to use it
- CRUD-style services over resources, which is most of what the boot camp builds.
- Public or shared APIs, where predictability matters more than cleverness.

## When NOT to use it / alternatives
- Highly interactive or real-time features (chat streams) may suit WebSockets.
- Clients that need flexible, nested reads in one request may suit GraphQL.
- Internal service-to-service calls at high volume may use gRPC.
- Pure actions that don't fit CRUD (`/orders/{id}/cancel`) are fine as `POST` sub-resources. Don't contort them.

## Common mistakes
- Verbs in paths: `/getShow`, `/createShow`. The method is the verb.
- `200 OK` for everything, with errors in the body. Clients and monitoring can't tell success from failure.
- `POST` returning 200 instead of 201 for a create.
- Returning `204`/`404` for an empty *collection*. "No results" is still a successful search: `200 []`.
- Putting the same identifier in both the path and the body, and then ignoring one of them. Which one wins?
- Returning internal models (with internal fields) directly instead of response DTOs.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 13 APIDesign/VideoContentService**: design and annotate `ShowController` endpoints for shows and
  episodes, backed by a `ContentRepository` that's "a Mock Repository intended to function as a replacement for an actual
  Database. DO NOT MODIFY THIS FILE". The tests use Spring's `MockMvc`.
  **Notes on the checked-in solution** (learner code, kept as is, and good to critique):
  `POST /show` returns `ResponseEntity.ok` (200) rather than 201. `GET /show/all` would conventionally be `GET /show`
  (or `/shows`), and it returns `204 No Content` when there are no shows instead of `200 []`.
  `POST /{showId}/season/{seasonNumber}/episode` declares path variables but reads show id and season from the body.
  **Flag (source):** `VideoContentServiceApplication`'s Javadoc ("Provides inversion of control for the SNS MLP by
  instantiating all of the dependencies needed by the SubscriptionDebugUtil") is copy-pasted from ATA 02 GroupWork/SubscribeAndSave's `App` class.
- [ACTIVITY] **ATA 14, P4, LBC, P5, CAP**: every project is a Spring REST service following (or deviating from) these
  conventions. Use this card as a review checklist. See [spring-boot](spring-boot.md).

## Check yourself
1. Which method and status code fit "create a new episode"?
2. Where should `genre=comedy` go for "list comedy shows": path, query, or body?
3. What's the right response to a search with zero results?
4. Which methods are idempotent, and why does that matter?
5. What's wrong with `GET /deleteShow?id=4`?

<details><summary>Answers</summary>

1. `POST` to the episodes collection, returning `201 Created` with the new resource (and ideally a `Location` header).
2. Query string. It's an optional filter, not an identity.
3. `200` with an empty array.
4. GET, PUT, and DELETE (and HEAD/OPTIONS). Clients and proxies may retry them safely after a timeout.
5. It uses a verb in the path and a GET for a destructive action (crawlers and prefetchers issue GETs freely). Use
   `DELETE /shows/4`.
</details>
