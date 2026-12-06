---
repo: ata-week-17
activity: DynamoDBTableDesign/IceCreamParlor
concepts: [C68, C67, C69, C82, C83, C79, C77, C78, C49]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — DynamoDBTableDesign/IceCreamParlor
**Source:** ata-week-17 / DynamoDBTableDesign/IceCreamParlor · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [13](00-module.md)

## What you built
Table designs for Recipes (`recipeId` partition key), Cartons (`cartonId` partition key), and Receipts (`receiptId` hash
key, `purchaseDate` range key), written as text and CloudFormation. Then the lambda phases, ending with Phase 4:
`iceCreamMaker.prepareIceCreamCarton(() -> ingredients.poll())`.

## Why it was designed this way
[ADDED] You've *used* these tables since module 09; now you design them. Phase 4's `Supplier` hands out one ingredient per
call until `poll()` returns `null`, so the maker pulls ingredients without knowing where they come from.

## What to notice
- Compare your Receipts design with module 09's table (`customerId` hash + `purchaseDate` range). Which is better depends on
  the access pattern: "all receipts for a customer, by date" favours `customerId` as the partition key, while "look up
  receipt R" favours `receiptId`. Table design is choosing which question gets the cheap answer.
- `totalPaid // double`: use a decimal type for money (`BigDecimal` in Java, stored as a DynamoDB number). The service
  already uses `BigDecimal`.

## Where people get stuck
- Designing keys from the entity's "natural ID" without listing the reads first.

## Flags in the source
- Phases 1–3 duplicate module 12 (flag 11). `double` money; committed `test-results/` (flag 42). `LambdaListsTests`
  missing (flag 5).

## Connects forward
[dynamodb-design-and-gsi](../../concepts/dynamodb-design-and-gsi.md); every later project starts with a table-design step.
