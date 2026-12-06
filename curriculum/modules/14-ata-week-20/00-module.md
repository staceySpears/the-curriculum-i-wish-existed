---
repo: ata-week-20
activity: (repo: Application, UserSystem, IntegrationTests, IntegrationTestPlan.md)
concepts: [C09, C03, C67, C84, C86, C15, C63]
gap_types: [Procedural, Environment, Contextual]
status: draft
---

# 14 — Integration testing a Spring Boot service (KenzieChat)

**Source repo:** `ata-week-20` · **Kind:** activity (single repo) · **Prerequisites:** 13

## Why this module exists
[ADDED] Unit tests prove a class works with mocks. Integration tests prove the running service works with its real dependencies: HTTP in, DynamoDB out. This module is about planning them (a written test plan) and writing them with Spring's test tooling.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [test-types](../../concepts/test-types.md) — the integration section: what to cover, what not to
- [test-case-design](../../concepts/test-case-design.md) — `IntegrationTestPlan.md` uses the same case format as module 01
- [spring-boot](../../concepts/spring-boot.md) — `@SpringBootTest`, `MockMvc`, configuration classes
- [infrastructure](../../concepts/infrastructure.md) — CloudFormation for the two tables; local DynamoDB via Docker (disabled here)

## The activity
[ACTIVITY]
- **Setup** (README): `aws cloudformation create-stack --stack-name kenziechat-users --template-body file://UserTable.yaml` and `--stack-name kenziechat-comments --template-body file://CommentTable.yaml`; run the app with `./gradlew bootRunDev`; test with `./gradlew :IntegrationTests:test`.
- **Application**: Spring Boot chat API (`CommentController`, `UserController`, `ContentModerationController`, `CommentService`, `ContentModerationService`, `CommentRepository`).
- **UserSystem**: a separate module with `UserService`, `UserDao`, `UserDto`.
- **IntegrationTests**: `DynamoDbInitializer` says "dynamodb-local is currently disabled! Since this assignment is all about integration tests, you should run" them "against live AWS". `CommentControllerTest` has "// Fix this test"; `ContentModerationControllerTest`: "Use this class to create your integration tests for the ContentModerationController"; `QueryUtility`: "// Add methods here".
- **IntegrationTestPlan.md**: a test-plan template, partly filled in by the learner.

## How to run it
From the repo root, after creating both stacks: `./gradlew bootRunDev` to run the service locally, and `./gradlew :IntegrationTests:test` for the integration suite (it calls live DynamoDB, so you need AWS credentials). Unit tests: `./gradlew test`. Delete both stacks afterwards.

## Module notes
[ADDED] Write the plan first: for each endpoint, list the happy path, each validation failure, and each dependency failure, and say what state the database must be in before and after. Integration tests share a real database, so give every test unique IDs (a UUID) instead of relying on cleanup order, and assert on what you can read back, not just the HTTP status. `QueryUtility` is the place for request helpers (`createUser`, `postComment`), so tests read as scenarios.

## Flags in the source
- `UserDao` Javadoc: "Allows access to and manipulation of Match objects" (copied from LittleLeague; flag 8).
- Class `userCreateRequest` starts with a lowercase letter, against Java naming conventions.
- `CommentControllerTest`: `// Fix this test` and `//CodeCite: Jet K.`; `QueryUtility` still says `// Add methods here`.
- The repo ships `local-dynamodb.sh`, but `DynamoDbInitializer` disables local DynamoDB, so the suite needs live AWS and costs money while the tables exist.

## After you finish
- [ata-week-20 (KenzieChat integration tests)](02-debrief-kenzie-chat.md)
