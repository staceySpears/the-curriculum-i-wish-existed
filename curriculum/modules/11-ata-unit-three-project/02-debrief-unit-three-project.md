---
repo: ata-unit-three-project
activity: ata-unit-three-project (project)
concepts: [C65, C66, C85, C77, C78, C69, C70, C09, C10, C15, C16, C17, C62, C63]
gap_types: [Conceptual bridge, Procedural, Environment, Contextual]
status: draft
---

# Debrief — ata-unit-three-project (project)
**Source:** ata-unit-three-project / ata-unit-three-project (project) · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [11](00-module.md)

## What you built
A serverless expense tracker: CRUD on expenses, expense lists that hold expense items, lookups by email. API Gateway calls
Lambda handlers → `ExpenseService` → `ExpenseServiceRepository` → DynamoDB. Dagger replaces the hand-written `App`
factory.

## Why it was designed this way
[ADDED] One handler per endpoint keeps each Lambda small and independently deployable. The service layer holds the rules
(validation, "item already in list", email must match), so the handlers only translate HTTP ↔ Java. Dagger makes the
object graph declarative and checks it at compile time: a missing dependency is a build error, not a runtime `null`.

## What to notice
- Error mapping lives in the handler: `InvalidDataException` → 400 with `ide.errorPayload()`. The service never knows about
  HTTP.
- `TaskThreeTest` checks **structure** by reflection (annotations, method names), not behavior. It's an introspection test:
  it grades how the code is wired.
- Task 4's integration cases describe the rules: list id doesn't exist, item doesn't exist, item already exists, item and
  list emails don't match. Each is a `throw` in the service.
- Lambda models (`lambda/models/Expense`) vs storage items (`dynamodb/ExpenseItem`) vs the converter between them: the
  DTO/model split from module 07, again.

## Where people get stuck
- Adding `@Provides ExpenseService` "to be safe", which fails `app_does_not_have_expense_service`.
- Forgetting that Dagger generates `DaggerExpenseServiceComponent` at **build** time. Until the annotations compile, the
  class doesn't exist and the IDE shows red.
- Integration tests need the stack deployed. They call the real API endpoint (`execute-api.<region>.amazonaws.com/Prod/`).

## Flags in the source
- Committed state incomplete for Tasks 3–4 (flag 44). Pipeline script S3 URL / `NoEcho` (flag 30). Title-only README.

## Connects forward
P4 (module 15) moves to Spring Boot, where the container does this wiring. Compare `@Component`/`@Inject` with
`@Service`/`@Autowired` ([spring-boot](../../concepts/spring-boot.md)).
