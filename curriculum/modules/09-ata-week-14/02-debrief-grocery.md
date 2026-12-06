---
repo: ata-week-14
activity: DynamoDBScan/Grocery
concepts: [C77, C78, C79, C80, C81, C15, C16, C56, C69, C70, C57, C31, C97, C39]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — DynamoDBScan/Grocery
**Source:** ata-week-14 / DynamoDBScan/Grocery · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [09](00-module.md)

## What you built
`scanFoodItemsWithLimit(exclusiveStartKey, limit)`: one page of results via `mapper.scanPage`, resuming from a given item.

## Why it was designed this way
[ADDED] Real tables are too big for one response (DynamoDB caps a response at 1 MB). Paging is how every client walks a
large table. The runner's "three scan calls" make the cursor visible.

## What to notice
- `scanPage` returns one `ScanResultPage`; `scan` returns a lazy list that pages for you. This activity wants manual control.
- The start key is a **map of key attributes only** (`"id"` → `AttributeValue`), not the whole item.
- In real code you'd pass `page.getLastEvaluatedKey()` back in. When it's `null`, you've reached the end.

## Where people get stuck
- Passing a non-key attribute in the start key map: `ValidationException`.
- Assuming `Limit` means "return exactly N". It means "evaluate at most N".

## Flags in the source
- Stale `//TODO` above finished code.

## Connects forward
The IceCream Phase 2 below does the same with a composite (hash + range) key. Module 13's `GetInvitesForEvent` returns
paginated results to an API caller.
