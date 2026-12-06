---
repo: ata-unit-two-project
activity: Unit Two Project (Tasks 1–7)
concepts: [C07, C08, C12, C17, C36, C40, C41, C59, C62, C63, C64, C85]
gap_types: [Contextual, Assumed prerequisite, Procedural]
status: draft
---

# Debrief — Unit Two Project (Tasks 1–7)
**Source:** ata-unit-two-project / Unit Two Project (Tasks 1–7) · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [07](00-module.md)

## What you built
Seven graded changes to an IAM/HR/warehouse system: permission checks for packing and invoicing, an employee-paycheck view with
role and department checks plus an audit log, `Employee extends User`, role-matching logic, and department creation with
duplicate detection.

## Why it was designed this way
[ADDED] It simulates joining a team: the architecture exists, the tasks are small, and the tests are the acceptance criteria.

## What to notice
- **Task 2** is the richest: throw `UserOrRoleNotFoundException` when lookups return `null`, check the requester's role and
  department, and log `log.info("Audit: User … viewed employee … paycheck information")`. The test verifies the log line by
  mocking `LogManager` statically ([logging](../../concepts/logging.md), [mocking](../../concepts/mocking.md)).
- **Task 5** `FunctionalRole.matches`: the checked-in solution collects role names and uses `containsAll(roleNames)`, a set
  inclusion check. A `Set` would make it O(n) instead of O(n·m).
- **Task 3**: inheritance for an "is-a" relationship (an employee *is* a user with pay data).
- Handlers are excluded from coverage (`@ExcludeFromJacocoGeneratedReport`) because they're meant to be thin
  ([aws-lambda](../../concepts/aws-lambda.md)).

## Where people get stuck
- Hunting for instructions; the tests are the instructions.
- Integration tests in `IntegrationTests/` that need a different setup from unit tests in `Application/`.
- `Mockito.spy` + `doReturn(...).when(spy)` syntax (Task 2 test).

## Flags in the source
- Instructions not checked in; tasks reconstructed from tests.
- `// Handler value: example.Handler` and logging of `System.getenv()` in handlers (security).

## Connects forward
P3 (module 11) replaces the hand-wired `App` with Dagger and adds DynamoDB and API Gateway events.
