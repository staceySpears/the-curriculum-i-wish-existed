---
repo: ata-week-20
activity: ata-week-20 (KenzieChat integration tests)
concepts: [C09, C03, C67, C84, C86, C15, C63]
gap_types: [Procedural, Environment, Contextual]
status: draft
---

# Debrief — ata-week-20 (KenzieChat integration tests)
**Source:** ata-week-20 / ata-week-20 (KenzieChat integration tests) · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [14](00-module.md)

## What you built
A written integration test plan and integration tests for a Spring Boot chat service: creating users and comments,
rejecting null and invalid users, and content moderation (spam detection, new-user post thresholds).

## Why it was designed this way
[ADDED] Mocks can't catch a misnamed table, a missing annotation, a serialization mismatch, or a bad Spring wiring.
Integration tests can. The plan document makes you decide coverage before you write code, so the suite has a reason
behind each test.

## What to notice
- Test names like `can_create_comment_UserNull` / `can_create_comment_invalidUser` are the controller's error contract.
  Each must assert a specific 4xx status, not just "not 200".
- `newUser_withValidInputs_postsOverThreshold` tests a *rule* (moderation) through the full stack, which is where
  integration tests earn their cost.
- Two Gradle modules (`Application`, `UserSystem`): the user system is a dependency the chat app calls, a small rehearsal
  for service boundaries.

## Where people get stuck
- Tests that pass alone and fail together, because they share data. Use unique IDs per test.
- Forgetting the stacks: every test fails with `ResourceNotFoundException`.

## Flags in the source
- `UserDao` "Match objects" Javadoc (flag 8); lowercase `userCreateRequest`; "// Fix this test" and "// Add methods here"
  left in; live-AWS requirement.

## Connects forward
P4 (module 15) ships with integration tests you must keep green and runs them against local DynamoDB (`local-dynamodb.sh`,
which this repo also ships but `DynamoDbInitializer` disables) ([test-types](../../concepts/test-types.md)).
