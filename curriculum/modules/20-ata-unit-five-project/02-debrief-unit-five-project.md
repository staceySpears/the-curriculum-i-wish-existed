---
repo: ata-unit-five-project
activity: ata-unit-five-project (project, Tasks 1–4)
concepts: [C58, C85, C72, C90, C91, C89, C34, C75, C54, C67, C17, C86]
gap_types: [Conceptual bridge, Procedural, Environment]
status: draft
---

# Debrief — ata-unit-five-project (project, Tasks 1–4)
**Source:** ata-unit-five-project / ata-unit-five-project (project, Tasks 1–4) · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [20](00-module.md)

## What you built
A customer service that records who referred whom by calling a separate referral microservice, a referral leaderboard
computed in parallel, and a Redis cache in front of the referral DAO.

## Why it was designed this way
[ADDED] The referral logic is its own service with its own table and deploy, so other apps could use it. The generated
client and shared model module keep the two sides in agreement about request and response shapes. The leaderboard walks a
referral *tree* per root customer, and the trees are independent, which makes the work naturally parallel. Reads of
direct referrals dominate, so they're cached.

## What to notice
- `ReferralTask.call()` walks the tree depth-first with an explicit `Stack` (module 09), recording each node's direct-referral
  count, then keeps its top 5. The service merges every task's top 5 and re-takes the top 5. That's correct because the
  global top 5 must be within the union of the local top 5s.
- `Callable` (returns a value, can throw) vs P4's `Runnable` (fire-and-forget). `Future.get()` blocks until that task finishes.
- `CachingReferralDao` and `NonCachingReferralDao` behind `ReferralDao`, with Dagger choosing one: the decorator pattern from
  modules 12 and 19, now checked by an introspection test.
- Gson needs a `TypeAdapter` for `ZonedDateTime` and a `TypeToken<ArrayList<ReferralRecord>>` to deserialize a generic list:
  the same erasure problem `TypeReference` solved for Jackson in module 09.

## Where people get stuck
- Shutting down the shared executor (flag 38): the first leaderboard request works, the second throws.
- Empty-string referrer IDs: the controller comment says to treat `""` as absent. Forgetting it creates referrals from "".
- Dev deployment cost: tear it down or stop the lab session.

## Flags in the source
- Per-request `shutdown()` and swallowed exceptions (flag 38). Invalidate-before-write. Copied Javadoc/headers (flag 8).
  Deploy-script dependencies (flag 30).

## Connects forward
The capstone (module 21) combines all of it: Spring Boot app, Lambda service, cache, CI/CD.
