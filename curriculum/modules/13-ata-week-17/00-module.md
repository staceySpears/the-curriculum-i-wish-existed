---
repo: ata-week-17
activity: APIDesign/VideoContentService, DynamoDBIndexDesign/LittleLeague, DynamoDBTableDesign/IceCreamParlor, GroupWork/KenzieEventPlanner
concepts: [C68, C67, C69, C82, C83, C79, C77, C78, C49]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# 13 — API design, index design, table design

**Source repo:** `ata-week-17` · **Kind:** activities (3) + group work · **Prerequisites:** 12

## Why this module exists
[ADDED] Design before code. You get a set of use cases and decide the URL shape (API design), the keys (table design), and the extra access paths (GSIs). These choices are expensive to change once data exists, which is why they get a week of their own.

## Read first (pre-lessons)
- [rest-api-design](../../concepts/rest-api-design.md) — resources, verbs, path vs query vs body, status codes
- [dynamodb-design-and-gsi](../../concepts/dynamodb-design-and-gsi.md) — access patterns → keys, GSI keys/projection, eventual consistency
- [spring-boot](../../concepts/spring-boot.md) — first contact: `@RestController`, `@RequestMapping`, `@PathVariable`, `@RequestBody`, `ResponseEntity`

## Revisit
- [dynamodb](../../concepts/dynamodb.md) — query with `withKeyConditionExpression`, `withIndexName`
- [infrastructure](../../concepts/infrastructure.md) — the `*Table.yaml` / `*_table.yaml` CloudFormation files
- [functional-interfaces-and-lambdas](../../concepts/functional-interfaces-and-lambdas.md) — IceCreamParlor Phase 4 `Supplier`
- [dtos-and-models](../../concepts/dtos-and-models.md) — `ShowCreateRequest` → `ShowInfo` → `ShowResponse`

## The activity
[ACTIVITY]
- **APIDesign/VideoContentService**: a Spring Boot app with a mock repository ("DO NOT MODIFY THIS FILE"). In `ShowController`: "// Create your endpoints here and add the necessary annotations". The learner built `POST /show`, `GET /show/{showId}`, `GET /show/all`, `POST /show/{showId}/season/{seasonNumber}/episode`, `GET /show/{showId}/season/{seasonNumber}/episode/{episodeNumber}`, `GET /show/{showId}/season/{seasonNumber}/episode/all`.
- **DynamoDBIndexDesign/LittleLeague**: `Match` POJO ("PARTICIPANTS: Add annotations as necessary…") plus `MatchDao.getHomeMatchesForTeam`, `getAwayMatchesForTeam`, `getAllMatchesForTeam` ("PARTICIPANTS: Implement."), querying GSIs `HomeTeamMatchesIndex` / `AwayTeamMatchesIndex` defined in `match_table.yaml`.
- **DynamoDBTableDesign/IceCreamParlor**: write `src/main/resources/{Recipes,Cartons,Receipts}-tabledesign.txt` and the matching `RecipesTable.yaml`, `CartonsTable.yaml`, `ReceiptsTable.yaml`; then lambda Phases 1–3 (same as module 12) and Phase 4: "use ingredientSupplier to get each ingredient" / "provide Supplier to prepareIceCream()".
- **GroupWork/KenzieEventPlanner**: an events/members/invites service (three CloudFormation tables, Dagger, activity classes). Its README walks through phases; `resources/gsiDesign.txt` asks you to design a GSI for `GetEventsForOrganizer`, and `EventDao` says "in Phase 3, replace this stub with a query to your new index".

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew apidesign-videocontentservice-test` per the repo README. Also `dynamodbindexdesign-littleleague-dao-test` and `-phase0-test` … `-phase3-test`, `dynamodbtabledesign-icecreamparlor-phase0`, `-phase1`, `-phase3`, `-test`, `groupwork-kenzieeventplanner-phase0`, `-phase2`, `-phase3`, `-phase4`. VideoContentService needs no AWS (mock repository). The rest do: Needs an AWS account with credentials configured (`aws configure`) — these activities talk to real DynamoDB tables. Create each table first with the `aws cloudformation create-stack … --template-body file://…/template.yaml` and `aws dynamodb batch-write-item --request-items file://…/seeddata.json` commands in the repo README, then run the tests. Delete the stacks afterwards (`aws cloudformation delete-stack --stack-name …`) so you aren't billed. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] Table design starts from the list of reads, not the list of fields. For each access pattern, write down the key you'd look it up by. The pattern you'll run most gets the base table's keys; the rest get GSIs (or turn out to be rare enough for a scan). A GSI is a second copy of the table, kept in sync by DynamoDB, with different keys. Reads from it are eventually consistent (`withConsistentRead(false)` is required), and you pay for its storage and writes.

## Flags in the source
- `VideoContentServiceApplication` Javadoc copied from the SubscribeAndSave "SNS MLP" app (flag 7).
- KenzieEventPlanner README references Amazon-internal tools (RDE workflows, Conduit, `ada`, tiny.amazon.com) and `com/amazon/ata` paths (flag 6). Three handlers share the Javadoc "Handles requests to get an event by ID."; `gsiDesign.txt` holds answered questions; compiled `bin/` is committed (flag 35).
- `LambdaLists` → nonexistent `LambdaListsTests` again (flag 5). Phases 1–3 of IceCreamParlor duplicate module 12's group activity (flag 11).
- Learner code: `ShowController.addEpisode` maps `{showId}`/`{seasonNumber}` in the path but reads them from the body; `seasonNumber` is a `String` in `getEpisode` and an `Integer` in `getAllEpisodes`. `Receipts-tabledesign.txt` stores `totalPaid // double` for money; `test-results/` is committed (flag 42).

## After you finish
- [APIDesign/VideoContentService](02-debrief-video-content-service.md)
- [DynamoDBIndexDesign/LittleLeague](02-debrief-little-league.md)
- [DynamoDBTableDesign/IceCreamParlor](02-debrief-ice-cream-parlor.md)
- [GroupWork/KenzieEventPlanner](02-debrief-kenzie-event-planner.md)
