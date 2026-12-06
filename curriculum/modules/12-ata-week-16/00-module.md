---
repo: ata-week-16
activity: InMemoryCaching/Orders, InMemoryCaching/KenzieGaming, LambdaExpressions/PriceManager, LambdaExpressions/NumberGenerator, LambdaExpressions/CustomerManager, LambdaExpressions/ShippingHelper, GroupActivity/IceCream
concepts: [C87, C88, C89, C75, C48, C49, C50, C51, C25, C08, C09]
gap_types: [Conceptual bridge, Procedural, Debugging]
status: draft
---

# 12 — In-memory caching and lambda expressions

**Source repo:** `ata-week-16` · **Kind:** activities (6) + group activity · **Prerequisites:** 11

## Why this module exists
[ADDED] Two tools for writing less code that does more. A cache trades memory and freshness for speed. A lambda lets you pass *behavior* as an argument. They meet in Guava's `CacheLoader.from(dao::method)`, where a method reference tells the cache how to load a miss.

## Read first (pre-lessons)
- [caching](../../concepts/caching.md) — hit/miss, staleness, eviction (size, time), Guava `LoadingCache`, composite keys
- [functional-interfaces-and-lambdas](../../concepts/functional-interfaces-and-lambdas.md) — `Function`, `Supplier`, `Consumer`, `Predicate`, method references, `forEach`/`removeIf`

## Revisit
- [equals-and-hashcode](../../concepts/equals-and-hashcode.md) — a cache key class needs both, or every lookup misses
- [layered-architecture](../../concepts/layered-architecture.md) — the caching DAO wraps (decorates) the real DAO
- [mocking](../../concepts/mocking.md) — verify the delegate is called once, not twice

## The activity
[ACTIVITY]
- **InMemoryCaching/Orders**: `CachingOnlineOrdersDAO`, "PARTICIPANTS: Instantiate a LoadingCache instance" and "call the cache to get the list of orders". The real `OnlineOrdersDAO` "will write to the console whenever it makes a call out to the DynamoDB for data", so you can watch the hits.
- **InMemoryCaching/KenzieGaming**: a group-membership service with Dagger and activity classes. You add `GroupMembershipCachingDao` ("// Create your cache here") and `GroupMembershipCacheKey` ("Remember to include the equals() and hashCode() methods!"), wire them into `CheckUserInGroupActivity`, and write two tests ("// Implement your test here").
- **LambdaExpressions/PriceManager**: `PriceCalculator.calculateTotalPrices(prices, Function<BigDecimal, BigDecimal> priceComputer)`. `PriceManager`: "Call PriceCalculator's method calculateTotalPrices by giving an argument that is a lambda expression…" for three states' tax/fee rules.
- **LambdaExpressions/NumberGenerator**: "replace second argument with a lambda expression that implements Supplier<Integer>".
- **LambdaExpressions/CustomerManager**: "Use List's forEach() method with a lambda expression to check the status for each customer, emailing each customer who has not accepted the new terms."
- **LambdaExpressions/ShippingHelper**: "Use list's removeIf method to remove orders larger than one item… on the list called orders, a copy of the argument orderList."
- **GroupActivity/IceCream**: `IceCreamParlorService` with "PHASE 1: Use removeIf() to remove any empty cartons", "PHASE 2: Use forEach() to add one scoop of each flavor", "PHASE 3: … use map() to convert List<Recipe> to List<Queue<Ingredient>>".

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew inmemorycaching-orders-test` per the repo README. Also `inmemorycaching-kenziegaming-test-phase0`, `-phase2`, `inmemorycaching-kenziegaming-groupmembershipcaching-test`, `lambdaexpressions-pricemanager-test`, `-numbergenerator-test`, `-customermanager-test`, `-shippinghelper-test`, `groupactivity-icecream-test-phase0` … `-phase3`. Orders and KenzieGaming read DynamoDB: Needs an AWS account with credentials configured (`aws configure`) — these activities talk to real DynamoDB tables. Create each table first with the `aws cloudformation create-stack … --template-body file://…/template.yaml` and `aws dynamodb batch-write-item --request-items file://…/seeddata.json` commands in the repo README, then run the tests. Delete the stacks afterwards (`aws cloudformation delete-stack --stack-name …`) so you aren't billed. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] A caching DAO is a decorator: same method signature as the real DAO, holds the real DAO, and answers from memory when it can. Callers can't tell the difference, which is the point. When you pick expiry, ask what happens when the underlying data changes. `expireAfterWrite` bounds how stale an entry can get. `expireAfterAccess` resets the clock on every read, so a frequently read entry that's wrong can stay wrong indefinitely unless writes invalidate it.

## Flags in the source
- Redundancy: `GroupActivity/IceCream` Phases 1–3 are the same service and the same three lambda tasks as module 13's `DynamoDBTableDesign/IceCreamParlor` Phases 1–3 (inventory flag 11). Do this one; in module 13, skim Phases 1–3 and focus on Phase 4 and the table design.
- Learner code: `PriceCalculator` calls `priceComputer.apply(price)` and discards the result, adding the original `price` (`BigDecimal` is immutable). `PriceManager`'s three methods compute with loops and never call `calculateTotalPrices`, so the TODOs are unaddressed. `CustomerManager` calls `checkCustomer` twice per customer (flag 41).
- `GroupMembershipCachingDaoTest`: `// CodeCite Jacobus C. Code Review 05.27.22.`

## After you finish
- [InMemoryCaching/Orders](02-debrief-orders-cache.md)
- [InMemoryCaching/KenzieGaming](02-debrief-kenzie-gaming.md)
- [LambdaExpressions/PriceManager](02-debrief-price-manager.md)
- [LambdaExpressions/NumberGenerator](02-debrief-number-generator.md)
- [LambdaExpressions/CustomerManager](02-debrief-customer-manager.md)
- [LambdaExpressions/ShippingHelper](02-debrief-shipping-helper.md)
- [GroupActivity/IceCream](02-debrief-ice-cream-lambdas.md)
