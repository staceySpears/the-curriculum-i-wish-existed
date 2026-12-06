---
repo: ata-week-14 (DynamoDBScan/ClothingStore, Grocery, IceCream); ata-week-17 (LittleLeague, EventPlanner, IceCreamParlor)
activity: 09 ClothingStore, Grocery, IceCream; 12 KenzieGaming; 13 *; 14; P3–CAP
concepts: [C77, C78, C79, C80]
gap_types: [Definitional, Contextual, Tradeoff, Procedural]
status: draft
---

# DynamoDB basics: tables, keys, `DynamoDBMapper`, load/query/scan, pagination
**Source:** ATA 09 DynamoDBScan/Grocery (`FoodItemDao.scanFoodItemsWithLimit`, "makes three scan calls to show the effects of using the LastEvaluatedKey") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Contextual, Tradeoff, Procedural

## The problem it solves
Earlier modules stored data in files and in-memory maps, which disappear on restart and can't be shared between servers.
A relational database (SQL) is one answer. **DynamoDB** is AWS's managed key-value/document database: no servers to run,
predictable fast lookups **by key** at any scale. The price: you must design around how you'll *look things up*,
because anything other than a key lookup is expensive.

## Definition
- **Table** holds **items** (rows), which have **attributes** (columns, but each item can have different ones).
- **Primary key**, one of two kinds:
  - **Partition key** only (a.k.a. *hash key*), unique per item. `FoodItems` uses `id`.
  - **Partition key + sort key** (a.k.a. *range key*). Items with the same partition key are stored together, ordered by
    the sort key. The pair must be unique.
- **`DynamoDBMapper`** maps Java classes to tables using annotations on getters:
  `@DynamoDBTable(tableName = "…")`, `@DynamoDBHashKey`, `@DynamoDBRangeKey`, `@DynamoDBAttribute`,
  `@DynamoDBTypeConverted(converter = …)` for types DynamoDB can't store natively (see [dates-and-ids](dates-and-ids.md)).
  The class needs a no-arg constructor and getters/setters.
- **Read operations:**

| Operation | Needs | Reads | Cost |
|---|---|---|---|
| `load(Class, hashKey[, rangeKey])` | full primary key | 1 item | cheapest |
| `query(Class, expr)` | partition key (+ optional sort-key condition) | items in one partition | proportional to matches |
| `scan(Class, expr)` | nothing | **every item in the table**, then filters | proportional to table size |

- **Write operations:** `save(obj)` (create or overwrite the whole item), `delete(obj)`.
- **Pagination:** one request returns at most 1 MB (or `withLimit(n)` items *evaluated*). The response's
  **`LastEvaluatedKey`** says where it stopped. Pass it back as **`ExclusiveStartKey`** to continue. `null` means done.
  `mapper.scanPage`/`queryPage` return one page. `mapper.scan`/`query` return a lazy list that fetches pages as you iterate.

## Mental model
A DynamoDB table is a **giant `HashMap` spread across many machines**. The partition key picks the machine and the slot.
The sort key keeps a small **sorted list inside that slot**. `load` is `map.get(key)`. `query` is "give me that slot's
sorted list, maybe a range of it". `scan` is "iterate over the entire map", which you'd never do in a hot path.

## Minimal example
```java
@DynamoDBTable(tableName = "Orders")
public class Order {
    private String customerId;     // partition key
    private String orderDate;      // sort key (ISO-8601 string sorts chronologically)
    private Integer totalCents;

    @DynamoDBHashKey(attributeName = "customerId")
    public String getCustomerId() { return customerId; }
    public void setCustomerId(String v) { customerId = v; }

    @DynamoDBRangeKey(attributeName = "orderDate")
    public String getOrderDate() { return orderDate; }
    public void setOrderDate(String v) { orderDate = v; }

    @DynamoDBAttribute(attributeName = "totalCents")
    public Integer getTotalCents() { return totalCents; }
    public void setTotalCents(Integer v) { totalCents = v; }
}

Order one = mapper.load(Order.class, "c-42", "2024-03-10T14:30:00Z");       // exact item

Order key = new Order(); key.setCustomerId("c-42");
DynamoDBQueryExpression<Order> q = new DynamoDBQueryExpression<Order>()
        .withHashKeyValues(key)
        .withRangeKeyCondition("orderDate", new Condition()
                .withComparisonOperator(ComparisonOperator.BEGINS_WITH)
                .withAttributeValueList(new AttributeValue().withS("2024-03")));
List<Order> march = mapper.query(Order.class, q);                           // one customer's March orders
```

## When to use it
- Access patterns known up front, all of them "get by key" or "get a range within a key".
- High scale, low-latency, serverless apps (pairs naturally with [aws-lambda](aws-lambda.md)).

## When NOT to use it / alternatives
- Ad-hoc queries, joins, or reporting across many attributes. A relational database (SQL) fits better.
- Don't **scan** in request paths. If you keep scanning on an attribute, add a GSI or redesign the key. See
  [dynamodb-design-and-gsi](dynamodb-design-and-gsi.md).

## Common mistakes
- Using `scan` + filter where a `query` on a key would work (works fine on 20 seed items, unusable on 20 million).
- Thinking `withLimit(10)` means "10 results". It's 10 items *evaluated* before the filter, so a page can come back with
  fewer, or even zero, results while `LastEvaluatedKey` is non-null.
- Stopping after the first page and silently losing data.
- `save` overwrites the **whole item**. Attributes you didn't set become null unless you configure the save behavior.
- Annotating fields instead of getters, or leaving out the no-arg constructor.
- Wrong region or missing AWS credentials (ResourceNotFoundException: the table "doesn't exist", but it's in another region).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 09 DynamoDBScan/ClothingStore**: a `main` that tests "on a real database connection" and "Should print
  the following: [SH_1248, SH_2345, SH_4872, SH_7845]"; DAO method marked "TODO: replace the below code".
- [ACTIVITY] **ATA 09 DynamoDBScan/Grocery**: `scanFoodItemsWithLimit(exclusiveStartKey, limit)` builds an
  `ExclusiveStartKey` map from `id` and calls `mapper.scanPage`. The runner "makes three scan calls to show the effects
  of using the LastEvaluatedKey". `FoodItem` shows the annotations on getters. The table comes from `template.yaml`
  (`KeySchema: id HASH`, `PAY_PER_REQUEST`). See [infrastructure](infrastructure.md).
- [ACTIVITY] **ATA 09 DynamoDBScan/IceCream**: scan with filter expressions over `Receipt` (dates via
  `ZonedDateTimeConverter`, sundae lists via a list converter). See the local lesson
  [filter expressions](../modules/09-ata-week-14/01-pre-filter-expressions.md).
- [ACTIVITY] **ATA 13** moves from scan to query and GSIs. **ATA 12, 14, P3–CAP** all persist through `DynamoDBMapper`.

## Check yourself
1. What's the difference between a partition key and a sort key?
2. You need one customer's orders from March. Load, query, or scan?
3. A scan with `withLimit(10)` and a filter returns 3 items and a non-null `LastEvaluatedKey`. Is that a bug?
4. How do you get the next page?
5. Why must `DynamoDBMapper` model classes have a no-arg constructor and setters?

<details><summary>Answers</summary>

1. The partition key decides where an item is stored (and must be unique on its own if there's no sort key). The sort key
   orders items that share a partition key, and the pair must be unique.
2. Query: partition key = customer, sort-key condition on the date.
3. No. The limit counts items *evaluated*, 7 of which failed the filter, and there are more items to read.
4. Pass the previous response's `LastEvaluatedKey` as the next request's `ExclusiveStartKey`.
5. The mapper creates an empty object and then calls setters to fill each attribute it reads.
</details>
