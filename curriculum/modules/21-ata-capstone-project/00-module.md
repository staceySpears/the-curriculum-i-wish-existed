---
repo: ata-capstone-project (team)
activity: (project)
concepts: [C67, C84, C68, C69, C70, C85, C72, C87, C86, C17, C15, C16, C18, C14, C09]
gap_types: [Contextual, Procedural, Environment]
status: draft
---

# 21 — Capstone team project: Events and users

**Source repo:** `ata-capstone-project (team)` · **Kind:** team project · **Prerequisites:** 20

## Why this module exists
[ADDED] The capstone uses the P5 architecture (Spring Boot app + Lambda service + Java client + shared model + frontend + CI/CD pipeline) with a team-chosen domain. It tests whether you can carry a feature through every layer and deploy it.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [spring-boot](../../concepts/spring-boot.md) — the app server
- [aws-lambda](../../concepts/aws-lambda.md) — `ServiceLambda` + `ServiceLambdaJavaClient`
- [dynamodb](../../concepts/dynamodb.md) — `EventRecord`/`UserRecord` with type converters
- [infrastructure](../../concepts/infrastructure.md) — `EventTable.yml`, `UsersTable.yml`, `deployDev.sh`, `createPipeline.sh`
- [group-work](../../concepts/group-work.md) — shared repo, roles, Vocareum lab sessions
- [git-and-workflow](../../concepts/git-and-workflow.md) — one repo owner, collaborators added

## The activity
[ACTIVITY] README: "Follow the instructions in the course for completing the group Capstone project." Setup: complete `setupEnvironment.sh` "with the group repo name and the github username of the team member holding the repo… Confirm these are in lower case"; create `lambda-table`; `./deployDev.sh`; `./createPipeline.sh`; "use the END LAB button in Vocareum instead of removing the pipeline each time."
- **API**: `EventController` (`/events`: `GET /{id}`, `POST`, `PUT /{eventId}`, `DELETE /{eventId}`, `GET /all`) and `UserController` (`/users`: `GET /{id}`, `POST`, `PUT /{id}`, `DELETE /{id}`).
- **Service rules** (`EventService`): `updateEventById` "checks to make sure that the user who has created the event is the only one able to make an update to that event"; `ResponseStatusException(BAD_REQUEST, …)` for "Id is Empty", "Id does not exist in the repository", "CreateEventRequest was either null or id was invalid". `addNewEvent` goes through the Lambda client, and `addNewEventLocally`/`getEventByIdToLocal` go straight to the repository.
- **Data**: `EventRecord` (table `events`, hash key `id`) stores its creating `user` and `listOfAttending` as JSON via `UserTypeConverter`/`CustomerTypeConverter`. A `CacheStore` is injected into `EventService`.
- **Tests**: `EventServiceTest`, `UserServiceTest` (unit); `EventControllerTest`, `UserControllerTest` (integration).

## How to run it
From the repo root: `./gradlew test` runs unit tests (`Application/`) and integration tests (`IntegrationTests/`). Integration tests start the Spring app against local DynamoDB in Docker (`./local-dynamodb.sh` or Testcontainers via `DynamoDbInitializer`), so Docker must be running. The frontend (`Frontend/`) is a webpack app: `npm install`, then `npm run` the script in `package.json`. Deploying (`setupEnvironment.sh`, `deployDev.sh`, `createPipeline.sh`) needs AWS and a boot-camp pipeline template that may no longer exist.

## Module notes
[ADDED] This is a **team repo** owned by a teammate (inventory flag 12). Its history is a single commit, so it can't show who wrote which part. The debrief describes the code as it stands and makes no claim about authorship. Read it top-down along one feature, "create an event": `EventController.addEvent` → `EventService.addNewEvent` → Lambda client → `ServiceLambda` → table, and back. Then compare with `addNewEventLocally`, which skips the Lambda. Two paths to the same write is a design choice to question: which one does production use, and why keep both?

## Flags in the source
- Team repo owned by a teammate; content may not be yours (flag 12). Single commit: authorship can't be determined.
- `EventRecord` repeats `@DynamoDBAttribute` on the setters of `user` and `listOfAttending`. The converter annotations are correctly on the getters, which is where the mapper reads them, so the setter copies are redundant. `EventServiceTest` keeps a second, commented-out `getEventById` test. Commented-out template code throughout (`//package …`, `// Create a Cache here if needed`, a commented `ResponseEntity.created(...)`).
- Deploy scripts depend on Vocareum and boot-camp templates (flag 30).

## After you finish
- [ata-capstone-project (team project)](02-debrief-capstone-project.md)
