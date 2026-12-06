---
repo: ata-week-28
activity: AdvancedCaching/Leaderboard
concepts: [C90, C91, C89, C87, C54, C86, C08, C65, C66]
gap_types: [Conceptual bridge, Environment, Debugging]
status: draft
---

# Debrief — AdvancedCaching/Leaderboard
**Source:** ata-week-28 / AdvancedCaching/Leaderboard · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [19](00-module.md)

## What you built
A thin `CacheClient` over a `JedisPool` and a read-through `CachingLeaderboardDao`: check Redis; on a miss, load from the
data source and `setex` with a 300 s TTL.

## Why it was designed this way
[ADDED] Wrapping Jedis in `CacheClient` means the DAO never touches Redis types, and tests can mock one small class. TTL
replaces explicit invalidation for data that may be a few minutes stale (high scores).

## What to notice
- `try (Jedis jedis = pool.getResource())` returns the connection to the pool. Without try-with-resources, the pool runs dry
  after a few calls and later calls hang.
- `getValue` returns `Optional<String>`, so absence is explicit and the DAO branches on `isEmpty()`. The line
  `score.map(Object::toString)` is a no-op on an `Optional<String>`.
- Redis stores strings; the DAO converts with `String.valueOf`/`Long.parseLong`.
- Null-key guards belong at the top of each method, before acquiring a connection (see flags).

## Where people get stuck
- Redis not running: `JedisConnectionException`. Run `./runLocalRedis.sh` first.

## Flags in the source
- Null-key checks test `jedis` instead of `key` (flag 48). Functional test is RDE-only (flag 9).
- `// CodeCite:` a Stack Overflow answer for the Optional conversion.

## Connects forward
GoodReads adds invalidation; P5 caches JSON-serialised lists.
