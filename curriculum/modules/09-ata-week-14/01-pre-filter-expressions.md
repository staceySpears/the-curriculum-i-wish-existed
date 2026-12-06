---
repo: ata-week-14 (DynamoDBScan/ClothingStore, DynamoDBScan/IceCream); ata-week-17 (KenzieEventPlanner delete condition)
activity: DynamoDBScan/ClothingStore, DynamoDBScan/IceCream
concepts: [C81]
gap_types: [Definitional, Procedural, Tradeoff]
status: draft
---

# DynamoDB filter and condition expressions
**Source:** ATA 09 ClothingDao.scanByClothingType (`withFilterExpression("clothingType = :clothingTypeToScan")`); ReceiptDAO (`"purchaseDate between :startDate and :endDate"`) · **Tags:** [ADDED] · **Gap type:** Definitional, Procedural, Tradeoff

## The problem it solves
A scan returns *every* item. Usually you only want some: shirts, or receipts from last week. A **filter expression**
tells DynamoDB to drop non-matching items **before sending them back**. A **condition expression** is the write-side
cousin: "only delete or update this item *if* it still looks like this", which protects against races and mistakes.

## Definition
- **Filter expression:** a string condition over attributes, applied **after** items are read. You still pay to read
  every scanned item. You just receive fewer.
  - Comparisons: `=`, `<>`, `<`, `<=`, `>`, `>=`, `between :a and :b`, `begins_with(attr, :p)`, `contains(attr, :v)`,
    `attribute_exists(attr)`, `attribute_not_exists(attr)`, combined with `AND` / `OR` / `NOT`.
  - **Placeholders:** values are `:name` and go in `withExpressionAttributeValues(Map<String, AttributeValue>)`.
    Attribute names that clash with reserved words (`name`, `date`, `status`, …) use `#n` with
    `withExpressionAttributeNames`.
- **Key condition expression** (query only): conditions on the partition and sort key. This narrows *what is read*, so it's
  efficient ([dynamodb-design-and-gsi](../../concepts/dynamodb-design-and-gsi.md)).
- **Condition expression** (on `save`/`delete`): the write fails with `ConditionalCheckFailedException` if the condition is
  false. The mapper's older style uses `ExpectedAttributeValue` maps.

## Mental model
A filter expression is a **bouncer at the exit**, not at the entrance. Everyone still walks through the building (you're
billed for the scan), but only the people on the list leave with you.

## Minimal example
```java
Map<String, AttributeValue> vals = new HashMap<>();
vals.put(":min", new AttributeValue().withN("50"));
vals.put(":cat", new AttributeValue().withS("books"));
Map<String, String> names = Map.of("#s", "status");          // "status" is a reserved word

DynamoDBScanExpression scan = new DynamoDBScanExpression()
        .withFilterExpression("category = :cat AND price >= :min AND #s <> :closed")
        .withExpressionAttributeNames(names)
        .withExpressionAttributeValues(addClosed(vals));      // add ":closed" too
List<Product> pricey = mapper.scan(Product.class, scan);

// Conditional delete: only if not already shipped
DynamoDBDeleteExpression del = new DynamoDBDeleteExpression()
        .withConditionExpression("attribute_not_exists(shippedAt)");
mapper.delete(order, del);                                    // throws ConditionalCheckFailedException if shipped
```

## When to use it
- Small tables or rare admin jobs where a scan is acceptable, to cut response size.
- Post-filtering query results on non-key attributes.
- Conditional writes, for optimistic concurrency and "only if exists" checks.

## When NOT to use it / alternatives
- As a substitute for good keys on hot paths. Filtering doesn't reduce read cost. Use a query on a key or GSI.

## Common mistakes
- Thinking a filter makes a scan cheap. Cost is driven by items *scanned*, not items *returned*.
- A placeholder in the expression missing from the values map (or vice versa), which causes a `ValidationException`.
- Using a reserved word directly (`status = :s`). Alias it with `#s`.
- Comparing dates stored as strings in different formats or zones. They must be the same ISO format to compare correctly
  ([dates-and-ids](../../concepts/dates-and-ids.md)).
- Combining `withLimit` and a filter and expecting `limit` results ([dynamodb](../../concepts/dynamodb.md)).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 09 DynamoDBScan/ClothingStore**: `scanByClothingType`: "Use the scan() method to retrieve all the items
  from the ClothingStore table that have a given clothing type". The checked-in solution uses
  `clothingType = :clothingTypeToScan`.
- [ACTIVITY] **ATA 09 DynamoDBScan/IceCream**: total sales "between fromDate and toDate (inclusive)" uses
  `purchaseDate between :startDate and :endDate`, with dates converted by `ZonedDateTimeConverter`.
- [ACTIVITY] Forward reference: **ATA 13 KenzieEventPlanner** `InviteDao` uses a `DynamoDBDeleteExpression` with an
  `ExpectedAttributeValue`, which is a conditional delete.

## Check yourself
1. Does a filter expression reduce the read capacity a scan consumes?
2. What goes in `withExpressionAttributeValues`?
3. When do you need `withExpressionAttributeNames`?
4. What exception does a failed condition expression throw?

<details><summary>Answers</summary>

1. No. Every scanned item is read and billed, and the filter only trims the response.
2. A map from `:placeholder` to `AttributeValue` for each value used in the expression.
3. When an attribute name is a DynamoDB reserved word (or contains special characters).
4. `ConditionalCheckFailedException`.
</details>
