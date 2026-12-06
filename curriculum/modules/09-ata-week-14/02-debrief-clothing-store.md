---
repo: ata-week-14
activity: DynamoDBScan/ClothingStore
concepts: [C77, C78, C79, C80, C81, C15, C16, C56, C69, C70, C57, C31, C97, C39]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — DynamoDBScan/ClothingStore
**Source:** ata-week-14 / DynamoDBScan/ClothingStore · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [09](00-module.md)

## What you built
`scanByClothingType`: a `DynamoDBScanExpression` with `.withFilterExpression("clothingType = :clothingTypeToScan")` and an
expression-attribute-values map, passed to `mapper.scan(Clothing.class, …)`.

## Why it was designed this way
[ADDED] The first read that isn't by key. You need it when the attribute you filter on isn't the partition key. You also
need to know it's the expensive option ([filter expressions](01-pre-filter-expressions.md)).

## What to notice
- Placeholders: `:name` for values (bound in the map), `#name` for attribute *names* that collide with reserved words.
- `mapper.scan` returns a `PaginatedScanList`, which is lazy: iterating it triggers more network calls as needed.
  Returning it as a `List` works, but calling `size()` loads every page.
- The filter runs **after** the read. Read capacity is consumed for every item in the table.

## Where people get stuck
- Writing the value straight into the expression string (`"clothingType = 'SHIRT'"`). Values must go through the map.
- Running before the CloudFormation stack and seed data exist: `ResourceNotFoundException`.

## Flags in the source
- Stale `//TODO: replace the below code` above the finished implementation.

## Connects forward
Module 13 replaces scans with query + GSI when the access pattern is known in advance
([dynamodb-design-and-gsi](../../concepts/dynamodb-design-and-gsi.md)).
