---
repo: ata-week-28
activity: AdvancedCaching/Leaderboard, AdvancedCaching/GoodReads
concepts: [C90, C91, C89, C87, C54, C86, C08, C65, C66]
gap_types: [Conceptual bridge, Environment, Debugging]
status: draft
---

# 19 — Advanced caching: Redis, TTL, invalidation

**Source repo:** `ata-week-28` · **Kind:** activities (2) · **Prerequisites:** 18

## Why this module exists
[ADDED] Module 12's cache lived inside one JVM, so every server had its own copy, and a restart lost it. Redis is a shared cache all servers read, with per-key TTL. Sharing raises the stakes on invalidation: one stale entry is now wrong for everyone.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [caching](../../concepts/caching.md) — distributed cache, TTL, invalidate-on-write, key design
- [optional-and-null](../../concepts/optional-and-null.md) — `CacheClient.getValue` returns `Optional<String>`
- [infrastructure](../../concepts/infrastructure.md) — local Redis in Docker (`runLocalRedis.sh`)
- [mocking](../../concepts/mocking.md) — mock `Jedis`/`JedisPool` in `CacheClientTest`
- [dependency-injection](../../concepts/dependency-injection.md) — Dagger `CachingModule` provides the `JedisPool`

## The activity
[ACTIVITY] README: start Redis with `./runLocalRedis.sh` ("Make sure you have docker installed and running").
- **AdvancedCaching/Leaderboard**: `CacheClient` (`setValue(key, seconds, value)` via `setex`, `getValue(key)` → `Optional<String>`, `invalidate(key)` → `boolean`), and `CachingLeaderboardDao.getHighScore(username)`, which reads through the cache with a 300-second TTL. `CachingModule` provides `new JedisPool(new JedisPoolConfig(), "localhost", 6379, 20000)`. Tests: `CacheClientTest`, `CacheClientInvalidationTest` (null keys must throw `IllegalArgumentException`), `CachingLeaderboardDaoTest`, and `CachingLeaderboardFunctionalTest`: "This test can only be run with the RDE workflow."
- **AdvancedCaching/GoodReads**: reading goals and logs (two CloudFormation tables). `CachingReadingLogDao implements ReadingLogDao` should cache `getBooksReadInYear(userId, year)` and invalidate it when a book is finished. Phase 2: `getGoalProgress_cacheMiss_takesAWhile` / `…cacheHit_quickAndEntryInCache`. Phase 4: `invalidateCache_markBookAsRead_emptyCache`, `invalidateCache_updateReadingFinished_emptyCache`, and four `doNotInvalidateCache_…` tests. Hint in the source: `// String key = "books-read::" + "::" + userId + year;`.

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew caching-leaderboard-phase1test` per the repo README. Also `caching-leaderboard-phase2test`, `caching-goodreads-phase0`, `-phase2`, `-phase4`. Redis via Docker (`./runLocalRedis.sh`). GoodReads also needs the two DynamoDB stacks (`aws cloudformation create-stack --stack-name goal-table …` and `reading-log-table …`, see README) and AWS credentials. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] Key design is the whole game. A key must contain every input that changes the answer (`userId` **and** `year`), use a clear prefix and separator (`books-read::<userId>::<year>`), and be computed by one helper used for reads, writes and invalidation alike. The Phase 4 tests describe the invalidation policy exactly: finishing a book changes the count, so invalidate; reading progress, setting a goal, or starting a book doesn't, so leave the entry alone.

## Flags in the source
- GoodReads key hint doubles the separator and omits one between `userId` and `year` (flag 36). `ReadingGoal`/`ReadingLog` Javadoc say "Represents a group" / "group membership" (flag 8). `CachingLeaderboardFunctionalTest`: "RDE workflow only" (flag 9).
- Learner code: GoodReads `getBooksReadInYear` calls `cacheClient.getValue(userId)`, ignores the result, always reads DynamoDB, and never writes the cache, so Phase 2's cache-hit test can't pass. Invalidation uses `userId` alone, not the full key. Leaderboard `CacheClient.setValue`/`getValue` check `jedis != null` instead of `key == null`, so the null-key tests don't get `IllegalArgumentException` (flag 48).

## After you finish
- [AdvancedCaching/Leaderboard](02-debrief-leaderboard.md)
- [AdvancedCaching/GoodReads](02-debrief-goodreads.md)
