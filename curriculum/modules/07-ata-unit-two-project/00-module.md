---
repo: ata-unit-two-project
activity: (whole project)
concepts: [C07, C08, C12, C17, C36, C40, C41, C59, C62, C63, C64, C85]
gap_types: [Contextual, Assumed prerequisite, Procedural]
status: draft
---

# 07 — Unit Two Project: IAM, HR, and warehouse services

**Source repo:** `ata-unit-two-project` · **Kind:** project (7 tasks) · **Prerequisites:** 06

## Why this module exists
[ADDED] The first project: a multi-module codebase you didn't write, Lambda-shaped entry points, services with role checks, and graded tasks. It combines modules 01–06 and introduces logging and Lambda without lessons.

## Read first (pre-lessons)
- [aws-lambda](../../concepts/aws-lambda.md) — the `lambda` packages are request handlers; this card explains what they are
- [logging](../../concepts/logging.md) — Task 2 grades an audit log line

## Revisit
- [layered-architecture](../../concepts/layered-architecture.md) — handler → service → DAO
- [inheritance-and-polymorphism](../../concepts/inheritance-and-polymorphism.md) — Task 3: `Employee extends User`
- [exceptions](../../concepts/exceptions.md) — custom exceptions (Task 6/7)
- [mocking](../../concepts/mocking.md) — the integration tests mock services, `LogManager`, and use `spy`
- [test-types](../../concepts/test-types.md) — unit vs integration modules; Jacoco exclusions
- [infrastructure](../../concepts/infrastructure.md) — `createPipeline.sh` and build scripts

## The activity
[ACTIVITY] README: "Follow the instructions in your unit 2 assignment page." The tasks survive only as test names:
- **TASK_1** `canPackItemTest_TASK_1` (warehouse `CanUserPackItem`).
- **TASK_2** `canViewEmployeeData_TASK_2`, `getEmployeePaycheckTest_TASK_2`, `missingUserRoleThrowsException_TASK_2`, `employeePaycheckLogsInfo_TASK_2` (must log `"Audit: User .* viewed employee .* paycheck information"`).
- **TASK_3** `employeeExtendsUser_TASK_3`.
- **TASK_4** `userHasRole_TASK_4`, `userDoesNotHaveRole_TASK_4`.
- **TASK_5** `canInvoiceClient_TASK_5`, `usesMatches_TASK_5` (`FunctionalRole.matches(List<Role>)`: "Compare incoming list to the ones required for this class").
- **TASK_6** `missingUserRoleThrowsException_TASK_6`.
- **TASK_7** `createNewDepartment_TASK_7`, `getDepartmentByName_TASK_7`, `throwExceptionDepartmentNameAlreadyExists_TASK_7`.
Code hints: "Hint - Look at the test in missingUserRoleThrowsException_TASK_2", "TODO Use this class property for Task 5, do not change this line", "TODO fill out this exception". 

## How to run it
From the repo root: `./gradlew test` runs every module's tests (unit tests in `Application/`, integration tests in `IntegrationTests/`). Filter one task with `./gradlew test --tests '*TASK_2'`. The task descriptions lived on the LMS; the test names (`…_TASK_n`) are the surviving spec.

## Module notes
[ADDED] [Reconstructed from tests] Work task by task: read the `_TASK_n` tests, find the class they construct, follow the call into the service, implement, re-run. The Lambda handler classes are thin wrappers (`App.employeeService().getEmployeePayCheck(event)`); the logic and the tests live in the services.

## Flags in the source
- Task instructions aren't in the repo (README points to the LMS); tasks are reconstructed from test names.
- Lambda handlers carry the leftover comment `// Handler value: example.Handler` and log `System.getenv()`, which on AWS includes temporary credentials (flag 29). Don't copy this.

## After you finish
- [Unit Two Project (Tasks 1–7)](02-debrief-unit-two-project.md)
