---
repo: ata-week-16
activity: InMemoryCaching/KenzieGaming
concepts: [C87, C88, C89, C75, C48, C49, C50, C51, C25, C08, C09]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# Debrief — InMemoryCaching/KenzieGaming
**Source:** ata-week-16 / InMemoryCaching/KenzieGaming · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [12](00-module.md)

## What you built
`GroupMembershipCachingDao` with `LoadingCache<GroupMembershipCacheKey, Boolean>`, `.maximumSize(7000)`,
`.expireAfterAccess(4, TimeUnit.HOURS)`, loaded from the delegate `GroupMembershipDao`. Plus a `final`
`GroupMembershipCacheKey(userId, groupId)` with `equals`/`hashCode`, and two unit tests.

## Why it was designed this way
[ADDED] "Is user X in group Y?" is read constantly and changes rarely, which is ideal for caching. The question takes *two*
values, so the key must be an object that compares by both.

## What to notice
- The key class: `private final` fields, `Objects.equals` on both, `Objects.hash`. Without `equals`/`hashCode`, every
  `new GroupMembershipCacheKey(…)` is a different key and the cache never hits.
- Only `CheckUserInGroupActivity` uses the caching DAO. Add/remove activities write through the plain DAO and **don't
  invalidate** the cache. Combined with `expireAfterAccess`, a membership that's checked often after removal can stay
  cached as `true` indefinitely. `expireAfterWrite`, or `invalidate(key)` on add/remove, fixes that. Name this trade-off
  in a design review.
- The tests mock the delegate and `verify(delegate, times(1))` across two calls. That's how you prove a cache hit.

## Where people get stuck
- A mutable key: if a field changes after insertion, the entry is unreachable.
- Wiring: the Dagger graph must give the activity the caching DAO, not the plain one.

## Flags in the source
- `// CodeCite Jacobus C. Code Review 05.27.22.` in the test.

## Connects forward
Module 19 moves the cache out of process into Redis, and P4/P5 add invalidation and metrics.
