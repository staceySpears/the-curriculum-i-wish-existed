---
repo: ata-unit-four-project (AsynchronousService, CloseReservationTask, ExecutorServiceConfig); ata-unit-five-project (Task 3: ReferralService, ReferralTask)
activity: 15 Unit Four Project; 20 Unit Five Project (Task 3)
concepts: [C58]
gap_types: [Definitional, Assumed prerequisite, Tradeoff, Debugging]
status: draft
---

# Concurrency: threads, executors, `Runnable`/`Callable`, and futures
**Source:** none taught. P4 `CloseReservationTask implements Runnable` and P5 `ReferralTask implements Callable<List<LeaderboardEntry>>` are the first uses · **Tags:** [ADDED] · **Gap type:** Definitional, Assumed prerequisite, Tradeoff, Debugging

> **Gap note:** C58 has no introducing activity. Both P4 and P5 require it.

## The problem it solves
Some work shouldn't block the request that triggered it ("release unpaid ticket reservations after N seconds"). Other work
is many independent, slow calls (one database query per referral tree) that could run **at the same time** instead of one
after another. Concurrency lets a program make progress on several tasks at once, at the cost of new kinds of bugs.

## Definition
- **Thread:** an independent path of execution within a program. Threads share the same heap (objects).
- **`Runnable`:** a task with `void run()` (no result, can't throw checked exceptions).
  **`Callable<V>`:** a task with `V call() throws Exception` (returns a result).
- **`ExecutorService`:** a **thread pool**. Submit tasks, and pooled threads run them, so you don't manage threads yourself.
  - `Executors.newFixedThreadPool(n)` or `newCachedThreadPool()`. Spring: `ThreadPoolTaskExecutor` (a `TaskExecutor` bean).
  - `execute(runnable)` is fire-and-forget. `submit(callable)` returns a **`Future<V>`**.
  - `future.get()` **blocks** until the result is ready (or rethrows the task's exception wrapped in `ExecutionException`).
  - `shutdown()` stops accepting new tasks and lets running ones finish. It's for when the **pool's owner** is done with it
    for good.
- **Race condition:** two threads read-modify-write shared state and interleave badly. Fixes: don't share (prefer
  immutable data and returning results), use thread-safe collections (`ConcurrentHashMap`, `ConcurrentLinkedQueue`),
  `AtomicInteger`, or `synchronized`.
- **Scheduling:** Spring's `@Scheduled(fixedRate = …)` runs a method periodically on a scheduler thread.

## Mental model
An executor is a **restaurant kitchen**: you put order tickets (tasks) on the rail, and the cooks (pool threads) pick them
up. A `Future` is the **buzzer** you're handed. `get()` means standing at the counter until it buzzes. Shared mutable state
is **two cooks seasoning the same pot without talking**.

## Minimal example
```java
ExecutorService pool = Executors.newFixedThreadPool(4);
try {
    List<Future<Integer>> futures = new ArrayList<>();
    for (String url : urls) {
        futures.add(pool.submit(() -> fetchWordCount(url)));   // Callable<Integer>, runs in parallel
    }
    int total = 0;
    for (Future<Integer> f : futures) {
        try {
            total += f.get();                                  // wait for each result
        } catch (ExecutionException e) {
            log.error("fetch failed", e.getCause());           // the task's own exception
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();                // restore the flag, then stop
            break;
        }
    }
    System.out.println(total);
} finally {
    pool.shutdown();                                           // the owner, done for good
}
```
Each task **returns** its result instead of adding to a shared counter, so there's no race to worry about.

## When to use it
- Independent, I/O-bound tasks (database calls, HTTP calls) that can overlap.
- Background or periodic work that must not block request threads.

- [ADDED] **Fan-out / fan-in:** submit every task first and keep the `Future`s (fan-out), then call `get()` on each to
  collect results (fan-in). Calling `get()` right after each `submit` makes the work sequential again (ATA 20 Task 3).
- [ADDED] **Check-then-act race:** "read a value, decide, write" is not atomic even when each step uses a thread-safe
  collection. Another thread can change the data between the read and the write. Re-read inside the critical step or use
  an atomic operation (ATA 15's reservation closer).

## When NOT to use it / alternatives
- Small or CPU-trivial work: thread overhead outweighs the gain.
- When order and simplicity matter more than speed. Sequential code is far easier to debug.
- For bulk transforms over collections, consider `parallelStream()` (with care), or keep it sequential.
- In AWS, a queue (SQS) plus workers or a scheduled Lambda can replace in-process background threads.

## Common mistakes
- **Shutting down a shared pool** in the middle of a reusable method. The next call throws `RejectedExecutionException`.
- **Swallowing `InterruptedException`** (`e.printStackTrace()`). Restore the flag with `Thread.currentThread().interrupt()`.
- Calling `get()` right after each `submit` in the same loop, which makes everything sequential again.
- Mutating a shared `ArrayList`/`HashMap` from several threads.
- Tests that depend on timing (`Thread.sleep`) are flaky. Inject the executor and use a same-thread executor in tests.
- Using `java.util.Stack`/`Vector` and thinking synchronization makes compound operations safe. It doesn't.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 15 Unit Four Project**: `ExecutorServiceConfig` defines a `ThreadPoolTaskExecutor` bean (4 threads) and a
  `ConcurrentLinkedQueue<ReservedTicket>` bean. A `Scheduler` calls `AsynchronousService.executeAsynchronously()`, which
  runs a `CloseReservationTask` (`Runnable`). The task polls one reservation and, if `Duration.between(...)` exceeds
  `time.to.purchase.ticket`, closes it, otherwise it re-queues it. Notes on the checked-in solution (learner code, marked
  "CodeCite: Darrian Collier"): it handles **one** queued ticket per run, so throughput depends on the schedule rate. The
  starter comment reads `//}Your code here` (stray brace).
- [ACTIVITY] **ATA 20 Unit Five Project, Task 3**: `ReferralService.getReferralLeaderboard()` submits one `ReferralTask`
  (`Callable`) per root referrer and merges each `Future`'s top five. The two constructors ("Necessary for testing, do not
  delete") exist so tests can inject an executor ([dependency-injection](dependency-injection.md)).
  **Flag (learner solution):** `executor.shutdown()` is called inside `getReferralLeaderboard()` on the service's own
  long-lived pool. A second call on the same instance (e.g. a warm Lambda container) would be rejected. Shut down at
  application end, or create the pool per call. Exceptions are swallowed with `printStackTrace()`. Left unchanged; see the
  module 20 debrief.

## Check yourself
1. `Runnable` vs `Callable`: which returns a value?
2. What does `future.get()` do if the task threw an exception?
3. Why is calling `get()` immediately after each `submit` in the same loop a mistake?
4. What's wrong with calling `shutdown()` at the end of a method on a pool stored in a field?
5. How does returning results from tasks avoid race conditions?

<details><summary>Answers</summary>

1. `Callable`.
2. It throws an `ExecutionException` wrapping the task's exception (`getCause()`).
3. Each `get()` waits for its task to finish before the next is submitted, so nothing runs in parallel.
4. The pool stops accepting work, so the next call on that object fails with `RejectedExecutionException`.
5. No two threads write the same object. The caller combines the results on one thread.
</details>
