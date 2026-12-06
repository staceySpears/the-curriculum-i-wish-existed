---
repo: ata-week-16 (InMemoryCaching/Orders, InMemoryCaching/KenzieGaming); ata-week-28 (AdvancedCaching/GoodReads, AdvancedCaching/Leaderboard); ata-unit-four-project (CacheStore); ata-unit-five-project (Task 4)
activity: 12 Orders, KenzieGaming; 15 Unit Four Project; 19 GoodReads, Leaderboard; 20 Unit Five Project
concepts: [C87, C88, C89, C90, C91, C92, C75]
gap_types: [Definitional, Tradeoff, Conceptual bridge, Assumed prerequisite]
status: draft
---

# Caching: in-memory, distributed, keys, invalidation, and the caching decorator
**Source:** ATA 12 InMemoryCaching/Orders ("PARTICIPANTS: Instantiate a LoadingCache instance"); ATA 19 AdvancedCaching/Leaderboard ("The TTL for our high scores should be 5 minutes") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Tradeoff, Conceptual bridge, Assumed prerequisite

> **Gap note (assumed-before-taught, C75):** the caching-DAO-wraps-real-DAO shape (a decorator) is used in module 12 but
> only named in module 19. **C91** (invalidation) is tested in P4 (`concertCacheUpdate_EvictFromCache`) before module 19
> teaches it. **C92** (hit/miss metrics) appears only in P4.

## The problem it solves
A DynamoDB read takes milliseconds and costs money. If the same 1,000 users load the same leaderboard 50 times a minute,
you're paying for 50,000 identical reads. A **cache** keeps recent answers in fast storage (local memory or Redis) so
repeat requests skip the database. The catch is **staleness**: the cached copy can be out of date when the source changes.

## Definition
- **Hit:** the answer is in the cache. **Miss:** it isn't, so you load it from the source (and usually store it).
  **Hit rate** = hits / requests.
- **Cache-aside (lazy loading):** on read, check the cache, and on a miss, read the source and populate the cache. This is
  the pattern used throughout the boot camp.
- **Eviction:** removing entries to bound memory, by size (`maximumSize`, least-recently-used) or by time.
- **TTL (time to live) / expiry:** an entry expires after N seconds (`expireAfterWrite`, Redis `SETEX`). It bounds how
  stale data can get.
- **Invalidation:** explicitly removing an entry when the underlying data changes (on write/update/delete), so the next
  read reloads it.
- **In-memory cache** (Guava `LoadingCache` with a `CacheLoader`): lives inside one JVM, very fast, lost on restart, and
  **not shared** between servers.
- **Distributed cache** (Redis, accessed with Jedis): a separate server shared by every instance. It survives app
  restarts and stores **strings**, so you serialize objects (JSON).
- **Cache key:** what identifies an entry. For multi-field lookups, use a **key object** with correct
  `equals`/`hashCode` (in-memory) or a **delimited string** (`"reading-log::" + userId + "::" + year`, in Redis).
- **Caching decorator (C75):** `CachingFooDao implements FooDao` wraps a `NonCachingFooDao`. Callers see the same
  interface, and caching is added without touching the original. Dagger or Spring chooses which implementation to inject.
- **Metrics:** counting hits and misses tells you whether the cache is worth its staleness cost.

## Mental model
A cache is the **notes app on your phone**: faster than calling the office (the database) to ask again, but if the
office changes something, your note is wrong until you update it (invalidate) or it's too old to trust (TTL). An
in-memory cache is *your own* notebook. Redis is a **shared whiteboard** that every server reads.

## Minimal example
```java
// In-memory: Guava LoadingCache wrapping a DAO (decorator)
public class CachingProductDao implements ProductDao {
    private final LoadingCache<String, Product> cache;

    public CachingProductDao(ProductDao delegate) {
        this.cache = CacheBuilder.newBuilder()
                .maximumSize(10_000)                         // bound memory
                .expireAfterWrite(10, TimeUnit.MINUTES)      // bound staleness
                .build(CacheLoader.from(delegate::getProduct));
    }
    @Override public Product getProduct(String sku) { return cache.getUnchecked(sku); }
    @Override public void saveProduct(Product p) {
        delegate.saveProduct(p);
        cache.invalidate(p.getSku());                        // invalidate on write
    }
}

// Distributed: Redis via Jedis, JSON values, TTL
try (Jedis jedis = pool.getResource()) {
    String key = "product::" + sku;
    String json = jedis.get(key);
    if (json == null) {                                       // miss
        Product p = dao.getProduct(sku);
        jedis.setex(key, 300, gson.toJson(p));                // 5-minute TTL
        return p;
    }
    return gson.fromJson(json, Product.class);                // hit
}
```

## When to use it
- Read-heavy data that changes rarely, where slightly stale results are acceptable (catalogs, profiles, leaderboards).
- Expensive computations or slow, rate-limited dependencies.
- **Distributed** when you run multiple instances that must see the same cached values, or need the cache to survive deploys.

- [ADDED] **Connection pool (`JedisPool`):** opening a Redis connection per call is slow, so a pool keeps a few open and lends
  them out. Always return one with try-with-resources (`try (Jedis jedis = pool.getResource()) { … }`); a leaked
  connection eventually empties the pool and calls hang (ATA 19, 20).

## When NOT to use it / alternatives
- Data that must be exactly current (account balances, inventory at checkout).
- Write-heavy data, where you'd invalidate more often than you'd hit.
- Low-traffic paths, where you'd pay the staleness risk and complexity for no measurable gain.
- A cache isn't the **source of truth**. Leaderboard says it plainly: "the dataSource object is our source of truth".

## Common mistakes
- **Unbounded caches** (no `maximumSize`, no expiry), which grow until the JVM runs out of memory and serve stale data forever.
- **Key collisions.** Concatenating fields without a separator (`userId + year`: user `"ab1"` + `"2023"` and user `"ab"` +
  `"12023"` both make `"ab12023"`). Always delimit.
- A key class without `equals`/`hashCode`, so every lookup misses (*Bridge B02*, see
  [equals-and-hashcode](equals-and-hashcode.md)).
- Forgetting to invalidate on update, so users see their old data after saving.
- Caching `null` or exceptions by accident. Decide what a miss on a non-existent item should do.
- Holding a Jedis connection without returning it to the pool (use try-with-resources).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 12 InMemoryCaching/Orders**: `CachingOnlineOrdersDAO` ("PARTICIPANTS: Instantiate a LoadingCache
  instance", "call the cache to get the list of orders"). The `ordersDAO` "will write to the console whenever it makes a
  call out to the DynamoDB", so you can *see* hits versus misses. A reflection test checks that a `LoadingCache` field
  exists ([test-types](test-types.md)). The checked-in solution builds `CacheBuilder.newBuilder().build(CacheLoader.from(
  ordersDAO::getOrdersByUser))` with no size or expiry, so it's unbounded and never stale-proofed (a design note, not a bug).
- [ACTIVITY] **ATA 12 InMemoryCaching/KenzieGaming**: "Create your cache here", "Implement your cache key class here", a
  composite key for group membership checks, and "Implement your test here" with a mocked DAO ([mocking](mocking.md)).
- [ACTIVITY] **ATA 15 Unit Four Project**: `CacheStore`, and evict-on-update tests (`concertCacheUpdate_EvictFromCache`).
- [ACTIVITY] **ATA 19 AdvancedCaching/Leaderboard**: implement `CacheClient.setValue(key, seconds, value)`, `getValue`
  (returns `Optional`, see [optional-and-null](optional-and-null.md)), and `invalidate` ("Checks whether the requested
  key exists before invalidating"). The service uses a "TTL for our high scores [of] 5 minutes".
  **Flag:** one test says "This test can only be run with the RDE workflow. Make sure you have run `rde stack provision`
  first." RDE is not available outside the original program. Use the repo's `runLocalRedis.sh` (Docker, see
  [infrastructure](infrastructure.md)) instead.
- [ACTIVITY] **ATA 19 AdvancedCaching/GoodReads**: `CachingReadingLogDao` wraps a `NonCachingReadingLogDao` provided by
  Dagger ("Creates and returns a ReadingLogDao instance. @param readingLogDao a NonCachingReadingLogDao"). This is the
  decorator, named at last (*Bridge B08*).
  **Flag:** the hint comment `// String key = "books-read::" + "::" + userId + year;` produces a doubled separator
  (`books-read::::`) and **no** separator between `userId` and `year`, which risks the collision described above. Use
  `"books-read::" + userId + "::" + year`.
  **Flag:** `ReadingGoal` and `ReadingLog` carry the Javadoc "Represents a group." / "Represents a group membership.",
  copy-pasted from KenzieGaming. Ignore it.
- *Bridge B12:* module 12's per-JVM cache becomes module 19's shared Redis cache. The interface stays the same and only the
  storage changes.

## Check yourself
1. Define hit, miss, and TTL.
2. Why does an in-memory cache give inconsistent results when there are three servers behind a load balancer?
3. What two settings stop a Guava cache from growing forever and serving stale data forever?
4. What's wrong with the key `userId + year`?
5. Why is the caching DAO written to implement the same interface as the non-caching DAO?

<details><summary>Answers</summary>

1. A hit is a value served from the cache, a miss means loading from the source, and TTL is how long an entry lives
   before it expires.
2. Each server has its own cache. An update on one server (and its invalidation) doesn't reach the others, so different
   requests see different data.
3. `maximumSize` (bounds memory) and `expireAfterWrite` (bounds staleness). `expireAfterAccess` evicts idle entries but
   does *not* bound staleness: every read resets its clock, so a hot entry can stay stale indefinitely without invalidation.
4. With no delimiter, different (userId, year) pairs can produce the same string and collide.
5. So callers don't change. DI swaps in the caching version, and caching stays a separate concern (the decorator pattern).
</details>
