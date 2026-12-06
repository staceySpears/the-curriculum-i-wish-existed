---
repo: ata-week-16
activity: InMemoryCaching/Orders
concepts: [C87, C88, C89, C75, C48, C49, C50, C51, C25, C08, C09]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — InMemoryCaching/Orders
**Source:** ata-week-16 / InMemoryCaching/Orders · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [12](00-module.md)

## What you built
`CachingOnlineOrdersDAO`: a `LoadingCache<String, List<Order>>` built with
`CacheBuilder.newBuilder().build(CacheLoader.from(ordersDAO::getOrdersByUser))`, and
`getOrdersByUser` → `orderCache.getUnchecked(userId)`.

## Why it was designed this way
[ADDED] The smallest real cache: one key type, one loader, no tuning. The console output from the real DAO shows misses
(it prints) and hits (silence).

## What to notice
- `CacheLoader.from(ordersDAO::getOrdersByUser)`: a method reference *is* the "how to load a miss" function.
- `getUnchecked` vs `get`: `get` throws checked `ExecutionException` if the loader fails. `getUnchecked` wraps it in an
  unchecked exception, which is fine when the loader throws no checked exceptions.
- No `maximumSize` or expiry: this cache grows forever and never refreshes. Acceptable for a demo; a memory leak in
  production.
- The test uses reflection to check that a `LoadingCache` field exists and was initialised ("Using reflection to detect a
  LoadingCache field").

## Where people get stuck
- Creating the cache inside `getOrdersByUser`: a new, empty cache per call, so it never hits.

## Flags in the source
- None.

## Connects forward
KenzieGaming adds size, expiry, and a composite key ([caching](../../concepts/caching.md)).
