---
repo: ata-week-28
activity: AdvancedCaching/GoodReads
concepts: [C90, C91, C89, C87, C54, C86, C08, C65, C66]
gap_types: [Conceptual bridge, Environment, Debugging]
status: draft
---

# Debrief — AdvancedCaching/GoodReads
**Source:** ata-week-28 / AdvancedCaching/GoodReads · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [19](00-module.md)

## What you built
A `CachingReadingLogDao` decorator over `NonCachingReadingLogDao` (both implement `ReadingLogDao`, and Dagger's `DaoModule`
chooses which one activities get), intended to cache yearly book counts and invalidate them when a book is finished.

## Why it was designed this way
[ADDED] Goal progress needs a count of books read this year, which is an expensive query ("takes a while"). It changes only
when a book is finished, so cache it and invalidate exactly then.

## What to notice
- Intended read path: `key = "books-read::" + userId + "::" + year` → `getValue` → hit: `Integer.parseInt` → miss:
  delegate, then `setValue(key, ttl, String.valueOf(count))`.
- Intended invalidation: in `updateReadingProgress`, when `isFinished`, invalidate the key for the **year of `timestamp`**.
  The checked-in code invalidates key `userId`, which is never the key that would be written.
- Phase 4's `doNotInvalidate…` tests are as important as the `invalidate…` ones: over-invalidating wastes the cache.

## Where people get stuck
- Copying the source's key hint verbatim: `"books-read::" + "::" + userId + year` yields `books-read::::u12023`, which
  can collide (user `u1` in 2023 vs user `u12` in 023).

## Flags in the source
- Key hint (flag 36). Learner `getBooksReadInYear` never caches; invalidation on the wrong key (flag 48). Wrong-entity Javadoc
  (flag 8).

## Connects forward
P5 (module 20) applies the same pattern to referral lists ([caching](../../concepts/caching.md)).
