---
repo: ata-week-2
activity: GroupWork/SubscribeAndSave
concepts: [C02, C04, C05, C06, C07, C22, C46, C55, C60, C62, C63, C65, C18]
gap_types: [Procedural, Debugging, Contextual, Conceptual bridge]
status: draft
---

# Debrief — GroupWork/SubscribeAndSave
**Source:** ata-week-2 / GroupWork/SubscribeAndSave · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [02](00-module.md)

## What you built
As a team, you read a layered application (`SubscriptionService` → `SubscriptionDAO` → `SubscriptionFileStorage`), exercised
it through `SubscriptionDebugUtil`, and made its tests pass.

## Why it was designed this way
[ADDED] Real jobs start with someone else's code. The activity is mostly *reading*: find where a request enters, where data
is stored, and where validation happens ([reading-unfamiliar-code](../../concepts/reading-unfamiliar-code.md)).

## What to notice
- Each layer has one job: the service validates customers and products and applies rules, the DAO converts, and storage reads
  and writes a file ([layered-architecture](../../concepts/layered-architecture.md)).
- `App` builds every object and passes dependencies into constructors. That's manual
  [dependency injection](../../concepts/dependency-injection.md), and Dagger automates it from module 06/11.
- `Subscription` uses a **Builder** (`Subscription.Builder`) for an object with many fields.
- Not-found returns `null`, while bad input throws `IllegalArgumentException` (`updateSubscription`'s Javadoc lists both).
  That's an implicit policy; see [optional-and-null](../../concepts/optional-and-null.md).

## Where people get stuck
- Trying to understand every class before running anything. Run the debug util, then trace one call.
- Tests that modify the storage file: `restoreSubscriptions` resets it between tests.

## Flags in the source
- `App` Javadoc mentions the "SNS MLP" (upstream project name); it's copied again into module 13.

## Connects forward
The same Service → DAO → storage shape becomes Lambda → Service → DynamoDB DAO in P2/P3 and Controller → Service →
Repository in Spring (module 13+).
