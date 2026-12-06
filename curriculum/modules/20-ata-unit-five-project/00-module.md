---
repo: ata-unit-five-project
activity: (project, Tasks 1–4)
concepts: [C58, C85, C72, C90, C91, C89, C34, C75, C54, C67, C17, C86]
gap_types: [Conceptual bridge, Procedural, Environment]
status: draft
---

# 20 — Unit 5 project: Referral marketing (Lambda service, threads, Redis)

**Source repo:** `ata-unit-five-project` · **Kind:** project · **Prerequisites:** 19

## Why this module exists
[ADDED] P5 splits the system in two: a Spring Boot customer app calls a separate Lambda-backed referral service through a generated Java client. Task 3 fans the leaderboard computation out over a thread pool, and Task 4 puts Redis in front of the referral DAO behind an interface.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [concurrency](../../concepts/concurrency.md) — `Callable`, `Future.get()`, executor lifecycle
- [caching](../../concepts/caching.md) — Redis cache-aside with invalidate-on-write
- [aws-lambda](../../concepts/aws-lambda.md) — the referral service handlers (`AddReferral`, `GetDirectReferrals`, `GetLeaderboard`, `GetReferralSummary`)
- [interfaces-and-abstract-classes](../../concepts/interfaces-and-abstract-classes.md) — `ReferralDao` interface with two implementations (Task 4)
- [optional-and-null](../../concepts/optional-and-null.md) — Task 1 hint: "You'll use Optional<> types to create your solution"

## The activity
[ACTIVITY] README: create the table (`aws cloudformation create-stack --stack-name referral-table --template-body file://ReferralTable.yaml --capabilities CAPABILITY_IAM`), `./runLocalRedis.sh`, `deployDev.sh` ("This might take 20 minutes…"; "Do not leave your development deployment running…"), `createPipeline.sh`.
- **Modules**: `Application` (Spring Boot customer service), `ReferralServiceLambda` (handlers, `ReferralService`, DAOs, Dagger), `ReferralServiceLambdaJavaClient` (HTTP client the app uses), `ReferralServiceLambdaModel` (shared request/response types).
- **Task 1** (`CustomerService`, "Task 1 - Add your code here"): customer CRUD that registers referrals with the referral service. Controller: "If the referrerId is an empty string, then treat is as not present." Completion tests: `referralServiceClient_addReferral_no_referrer`, `…_with_valid_referrer`, `getReferrals_multiple`.
- **Task 2**: referral bonus and leaderboard through the client (`getReferralSummary`, `getLeaderboard`).
- **Task 3**: `ReferralService.getReferralLeaderboard()` submits one `ReferralTask` (a `Callable<List<LeaderboardEntry>>`) per root customer to an executor and merges the top 5. Tests: `checkForRunnableReferralTask`, `getReferralLeaderboard_verifyCallsExecutor`.
- **Task 4**: `ReferralDao` must be an interface implemented by `NonCachingReferralDao` and `CachingReferralDao` (`checkForDaoInterfaces`). `CachingReferralDao` caches lists as Gson JSON under `"ReferralKey::%s"` with a one-hour TTL and invalidates on `addReferral`.

## How to run it
From the repo root: `./gradlew test` for unit tests; completion tests per README task names such as `./gradlew marketing-task-1-part1-test` and `marketing-integration-task1-test` … `task4-test` (see `build.gradle`). Redis via `./runLocalRedis.sh` (Docker). The referral table and the dev deployment need AWS (`deployDev.sh`, ~20 min; tear down with `./cleanupDev.sh`).

## Module notes
[ADDED] Task 3's shape is fan-out/fan-in: submit every task first (keeping the `Future`s), *then* `get()` each one. Calling `get()` right after each `submit` makes it sequential again. The executor's lifecycle belongs to whoever created it. A long-lived service-level pool must not be shut down per request (see flags). In Task 4, invalidate *after* the database write, not before. Otherwise a read that lands between the two re-caches the old list for an hour.

## Flags in the source
- `ReferralService.getReferralLeaderboard()` calls `executor.shutdown()` on the instance's long-lived pool, so a second call fails with `RejectedExecutionException` (flag 38). Exceptions from `Future.get()` are swallowed with `printStackTrace()`.
- `CachingReferralDao.addReferral` invalidates *before* writing to DynamoDB (race window for stale re-caching). `NonCachingReferralDao` Javadoc: "Match objects" (flag 8). `ReferralServiceTest` header says `expenseService.getExpenseById` (copied from P3).
- README title "ATA-Unit-Five-Project-Solution"; deploy scripts depend on Vocareum and boot-camp S3 templates (flag 30).

## After you finish
- [ata-unit-five-project (project, Tasks 1–4)](02-debrief-unit-five-project.md)
