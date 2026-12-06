---
repo: ata-week-14
activity: DynamoDBScan/IceCream
concepts: [C77, C78, C79, C80, C81, C15, C16, C56, C69, C70, C57, C31, C97, C39]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — DynamoDBScan/IceCream
**Source:** ata-week-14 / DynamoDBScan/IceCream · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [09](00-module.md)

## What you built
In an existing Ice Cream Parlor service: a date-range sales total (Phase 1), paginated receipts (Phase 2), and a JSON
type converter that stores a `List<Sundae>` in one attribute (Phase 3).

## Why it was designed this way
[ADDED] The same scan skills, now inside a layered, Dagger-wired app (DAO module, `IceCreamParlorServiceComponent`). Phase 3
answers a question DynamoDB raises: how do you store a nested object? The answer here is to serialize it to a String.

## What to notice
- Phase 1 filter: `"purchaseDate between :startDate and :endDate"`. It works on Strings because `ZonedDateTimeConverter`
  writes ISO-8601, which sorts lexically in time order (as long as every value uses the same zone offset).
- Phase 2 start key has **two** attributes (`customerId` + `purchaseDate`) because the Receipts table has a composite key.
- Phase 3: `SundaeConverter implements DynamoDBTypeConverter<String, List<Sundae>>`. `convert` → `writeValueAsString`,
  `unconvert` → `readValue(…, new TypeReference<List<Sundae>>(){})`. The anonymous `TypeReference` subclass keeps the
  generic type that erasure would otherwise lose.
- `createCustomerReceipt` sums prices with `stream().map(Sundae::getPrice).reduce(BigDecimal.ZERO, BigDecimal::add)`, a
  preview of module 12's lambdas and module 17's streams.

## Where people get stuck
- Phase 0 fails until the stack is created. It checks that `expectedTable_exists`.
- Phase 1 "no receipts" test looks into the future; an off-by-one in the date bounds shows up here.

## Flags in the source
- Javadoc "At least limit number of records" should be *at most* (flag 40). `LambdaListsTests` doesn't exist (flag 5).
- `// CodeCite: Q&A 05.02.22. Yacobus/Behzod` credits a Q&A session.

## Connects forward
The same parlor returns in module 12 (lambdas) and module 13 (table design). Modules 09 → 12 → 13 are one evolving codebase.
