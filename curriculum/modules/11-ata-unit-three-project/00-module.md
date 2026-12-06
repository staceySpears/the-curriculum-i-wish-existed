---
repo: ata-unit-three-project
activity: (project)
concepts: [C65, C66, C85, C77, C78, C69, C70, C09, C10, C15, C16, C17, C62, C63]
gap_types: [Conceptual bridge, Procedural, Environment, Contextual]
status: draft
---

# 11 — Unit 3 project: Expense service (Lambda + DynamoDB + Dagger)

**Source repo:** `ata-unit-three-project` · **Kind:** project · **Prerequisites:** 10

## Why this module exists
[ADDED] P3 is a serverless REST API: API Gateway invokes one Lambda handler per endpoint, each calling a shared `ExpenseService` backed by DynamoDB. The new idea is replacing hand-written wiring with Dagger, and proving it with introspection tests.

## Read first (pre-lessons)
- [dependency-injection](../../concepts/dependency-injection.md) — the Dagger section: `@Module`, `@Provides`, `@Component`, `@Inject`

## Revisit
- [aws-lambda](../../concepts/aws-lambda.md) — `RequestHandler<APIGatewayProxyRequestEvent, APIGatewayProxyResponseEvent>`
- [dynamodb](../../concepts/dynamodb.md) — `ExpenseServiceRepository`
- [dtos-and-models](../../concepts/dtos-and-models.md) — `ExpenseItemConverter`, lambda `models/` vs `dynamodb/` items
- [test-types](../../concepts/test-types.md) — unit (`Application/`) vs integration (`IntegrationTests/`) vs introspection

## The activity
[ACTIVITY] The README is title-only and the repo has a single commit ("submission1"). The tasks are reconstructed from the tests (`IntegrationTests/.../introspection/TaskThreeTest`, `TaskFiveTest`, and `integration/*Test`).
- **Layout:** `expense/lambda/` (handlers: `CreateExpense`, `RetrieveExpense`, `UpdateExpense`, `DeleteExpense`, `RetrieveExpensesByEmail`, `CreateExpenseList`, `AddExpenseItemToList`, `RemoveExpenseItemFromList`, `RetrieveExpenseListsByEmail`), `expense/service/` (`ExpenseService`, `ExpenseServiceComponent`, exceptions, `ExpenseItemConverter`), `expense/dynamodb/` (`ExpenseServiceRepository`, `ExpenseItem`, `ExpenseItemList`), `App`, `template.yml`.
- **Handlers** log the request ("Logging the request json to make debugging easier."), get the service via `App.expenseService()`, and contain `// Your Code Here` blocks: parse the body with Gson, call the service, and map `InvalidDataException` → 400.
- **Task 3 (Dagger)**, per `TaskThreeTest`: `app_has_module_annotation`, `app_has_expense_service_repository`, `app_does_not_have_expense_service`, `app_has_expense_item_converter`, `expense_service_component_exists`, `check_app_for_expense_service_component`. So `App` becomes a `@Module` that `@Provides` the repository and converter (but **not** the service), and `ExpenseServiceComponent` becomes a `@Component` exposing `expenseService()`.
- **Task 4:** `ExpenseService.addExpenseItemToList` / `removeExpenseItemFromList` (integration tests: `expenseItemAlreadyExistsTest`, `expenseItemAndListIdEmailDoesNotMatchTest`, …).
- **Task 5** (`TaskFiveTest`): `getExpenseListByEmail` returns lists with their items populated.

## How to run it
From the repo root: `./gradlew test` runs every module's tests (unit tests in `Application/`, integration tests in `IntegrationTests/`). Filter one task with `./gradlew test --tests '*TASK_2'`. The task descriptions lived on the LMS; the test names (`TaskThreeTest`, `TaskFiveTest`, `integration/*Test`) are the surviving spec. Deploying needs AWS: `setupEnvironment.sh` / `createPipeline.sh` build a CodePipeline from a boot-camp template (see flags); `cleanup.sh` tears it down.

## Module notes
[ADDED] Why `App` must not `@Provides` the `ExpenseService`: the service's constructor is annotated `@Inject`, so Dagger already knows how to build it from the repository and converter it gets from the module. A `@Provides` method for it would duplicate that recipe, and the introspection test forbids it. Handlers can't use constructor injection because Lambda instantiates them with a no-arg constructor, so they ask a component (`DaggerExpenseServiceComponent.create().expenseService()`) instead. Build the component once (in a static field) so warm invocations reuse it.

## Flags in the source
- Checked-in state is incomplete: `App` lacks `@Module`, `ExpenseServiceComponent` is an empty interface, and `addExpenseItemToList`/`removeExpenseItemFromList` are still `// Your Code Here` stubs. `TaskThreeTest` and the Task 4 integration tests fail as committed (flag 44). This is the state of the single commit "submission1"; it isn't known whether later work existed elsewhere.
- README is title-only; task text lived on the LMS.
- `createPipeline.sh` fetches its template from a boot-camp S3 URL that may be gone; the `GithubToken` parameter is a plain `String` without `NoEcho` (flag 30).

## After you finish
- [ata-unit-three-project (project)](02-debrief-unit-three-project.md)
