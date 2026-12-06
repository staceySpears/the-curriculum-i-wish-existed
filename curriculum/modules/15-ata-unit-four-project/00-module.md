---
repo: ata-unit-four-project
activity: (project)
concepts: [C58, C67, C84, C68, C69, C87, C91, C92, C86, C09, C31, C57]
gap_types: [Conceptual bridge, Procedural, Environment, Debugging]
status: draft
---

# 15 — Unit 4 project: Concert ticket system (Spring Boot, cache, background tasks)

**Source repo:** `ata-unit-four-project` · **Kind:** project · **Prerequisites:** 14

## Why this module exists
[ADDED] P4 is a full Spring Boot service with a browser frontend. It has three new moving parts: an in-process concert cache with explicit eviction, a background job that closes unpaid reservations, and the thread pool that runs that job.

## Read first (pre-lessons)
- [concurrency](../../concepts/concurrency.md) — `ExecutorService`/`TaskExecutor`, `Runnable` vs `Callable`, thread-safe collections, why shared state is dangerous

## Revisit
- [spring-boot](../../concepts/spring-boot.md) — controllers, services, `@Configuration`/`@Bean`, `@Scheduled`, `@Value`
- [caching](../../concepts/caching.md) — manual cache-aside with eviction on write
- [dynamodb](../../concepts/dynamodb.md) — Spring Data `CrudRepository` instead of `DynamoDBMapper` by hand
- [rest-api-design](../../concepts/rest-api-design.md) — reserve → purchase as two resources

## The activity
[ACTIVITY] README: "Follow the instructions in your unit 4 assignment page." Tasks are reconstructed from `// TODO - Task n` comments and the tests.
- **Concerts** (`ConcertController`/`ConcertService`): CRUD. `findByConcertId` checks the cache first ("Check if concert is cached and return it if true"); update/delete evict. "If there are no concerts, then return a 204".
- **Cache** (`config/CacheStore`): a Guava `Cache<String, Concert>` with "Write your code here" in `get`/`evict`/`add`. `CacheConfig` builds it with `new CacheStore(120, TimeUnit.SECONDS)`.
- **Task 2/3**: `ReservedTicketController`, "reserveTicket() - POST" and "getAllReserveTicketsByConcertId() - GET `/concerts/{concertId}`". `ReservedTicketService` adds each new reservation to a `ConcurrentLinkedQueue<ReservedTicket>` bean.
- **Task 5**: `PurchasedTicketController`, "purchaseTicket() - POST".
- **Background closing**: `Scheduler` (`@Scheduled(fixedDelay = 200)`) → `AsynchronousService.executeAsynchronously()` → submits a `CloseReservationTask` (a `Runnable`) to a `ThreadPoolTaskExecutor` (core/max pool 4, `ExecutorServiceConfig`). The task closes reservations older than `time.to.purchase.ticket` seconds (120; 60 in `application-local.properties`).
- **Integration tests**: `CacheManagerTest` (`concertCache_InsertIntoCache`, `concertCacheUpdate_EvictFromCache`), `CloseReservationTaskTest` (`closeReservation_timeElapses`, `closeReservation_notClosePurchasedTicket`), controller tests, and `MetricsRegistryTest` with its tests commented out.

## How to run it
From the repo root: `./gradlew test` runs unit tests (`Application/`) and integration tests (`IntegrationTests/`). Integration tests start the Spring app against local DynamoDB in Docker (`./local-dynamodb.sh` or Testcontainers via `DynamoDbInitializer`), so Docker must be running. The frontend (`Frontend/`) is a webpack app: `npm install`, then `npm run` the script in `package.json`. Deploying (`setupEnvironment.sh`, `createPipeline.sh`) needs AWS and a boot-camp pipeline template that may no longer exist.

## Module notes
[ADDED] The reservation flow is a small state machine: reserved (open) → purchased, or reserved → closed (timed out). Write the transitions down before you touch the code. Every bug in this project is a transition that a stale copy of the data allowed. The queue holds *snapshots* of reservations taken at reserve time. Anything that decides from a snapshot instead of re-reading the current record can undo a purchase. `ConcurrentLinkedQueue` makes `poll`/`add` thread-safe, but it doesn't make check-then-act sequences (read, decide, write) atomic.

## Flags in the source
- Hand-traced: `CloseReservationTask` decides from the **queued snapshot**'s `getTicketPurchased()`. If the ticket was bought after it was queued, the snapshot still says unpurchased, and the task rewrites the record with `ticketPurchased = false` and `reservationClosed = true` once the window passes. `PurchasedTicketService.purchaseTicket` loads the reservation *before* checking `reservedTicketId == null`, and an unknown id gives `NullPointerException` instead of 400 (flag 45).
- `MetricsRegistryTest`: every test is commented out, so cache metrics are untested. `CacheConfig` has `@EnableCaching` but the app uses its own `CacheStore`, not Spring's cache abstraction.
- `//CodeCite: Darrian Collier` in `CloseReservationTask`; stale `//}Your code here`.
- README is one line; `createPipeline.sh` S3 template / `GithubToken` without `NoEcho` (flag 30).

## After you finish
- [ata-unit-four-project (project)](02-debrief-unit-four-project.md)
