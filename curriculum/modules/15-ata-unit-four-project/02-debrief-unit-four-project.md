---
repo: ata-unit-four-project
activity: ata-unit-four-project (project)
concepts: [C58, C67, C84, C68, C69, C87, C91, C92, C86, C09, C31, C57]
gap_types: [Conceptual bridge, Procedural, Environment, Debugging]
status: draft
---

# Debrief — ata-unit-four-project (project)
**Source:** ata-unit-four-project / ata-unit-four-project (project) · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [15](00-module.md)

## What you built
A concert ticketing API and admin/purchase web pages: concert CRUD with a 120-second write-expiry cache, ticket reservation,
ticket purchase, and a scheduled background task that closes reservations not paid for in time.

## Why it was designed this way
[ADDED] Reservations need a deadline, but no HTTP request arrives "when the deadline passes". Something has to poll. The
`@Scheduled` method runs every 200 ms and hands work to a thread pool, so the polling never blocks request threads. The
cache sits in front of the most-read entity (concerts) and is evicted on every write, so readers don't see deleted or
outdated concerts for up to 120 s.

## What to notice
- **Cache-aside**: `get` → miss → load from the repository → `add`. Update/delete → `evict`. `expireAfterWrite(120 s)` is
  the safety net if an eviction is missed.
- **Executor vs scheduler**: `@Scheduled(fixedDelay = 200)` decides *when*; `TaskExecutor.execute(task)` decides *where*
  (one of 4 pool threads). A fixed pool bounds how many tasks run at once.
- **One item per tick**: each `CloseReservationTask` polls a single reservation and re-queues it if it's not yet due. Throughput
  is 5 checks per second regardless of queue length, so a long queue means late closures.
- **Stale snapshot** (flag 45): the task should re-read the reservation and check *its* purchased flag before closing it.
  `closeReservation_notClosePurchasedTicket` only covers a ticket whose *queued* copy is marked purchased.
- `AsynchronousService` pulls beans from `ApplicationContext` on every call. Constructor injection would be simpler and
  testable.

## Where people get stuck
- Integration tests failing because Docker isn't running (local DynamoDB).
- Timing-based tests: with `time.to.purchase.ticket=60` locally, a test that waits less than that sees nothing close.
- Returning `null` from controllers where the TODO says "Return your ReservedTicketResponse instead of null".

## Flags in the source
- Stale-snapshot overwrite and null-check order (flag 45). Metrics tests commented out; unused `@EnableCaching`. Pipeline
  script (flag 30).

## Connects forward
P5 (module 20) uses `Callable` + `Future` to fan work out and collect results, and moves the cache to Redis
([concurrency](../../concepts/concurrency.md), [caching](../../concepts/caching.md)).
