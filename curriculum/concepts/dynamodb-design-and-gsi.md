---
repo: ata-week-17 (DynamoDBIndexDesign/LittleLeague, DynamoDBTableDesign/IceCreamParlor, GroupWork/KenzieEventPlanner)
activity: 13 LittleLeague, IceCreamParlor, KenzieEventPlanner; P3–CAP
concepts: [C82, C83]
gap_types: [Definitional, Tradeoff, Procedural, Conceptual bridge]
status: draft
---

# DynamoDB table design from access patterns, and Global Secondary Indexes
**Source:** ATA 13 KenzieEventPlanner `gsiDesign.txt` ("Explain why we cannot use load or query on the base table to retrieve this data."); ATA 13 LittleLeague `Match` (`HomeTeamMatchesIndex`, `AwayTeamMatchesIndex`) · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Tradeoff, Procedural, Conceptual bridge

## The problem it solves
In [dynamodb](dynamodb.md) you saw that only key lookups are cheap, and scans read everything. So the question is what to
do when you need data by an attribute that *isn't* the key ("all events for organizer X", "all home games for team Y").
In SQL you'd add an index and write any query you like. In DynamoDB you design the **keys around your access patterns up
front**, and add a **Global Secondary Index (GSI)** for each extra pattern.

## Definition
- **Access pattern:** a concrete read your application makes, e.g. "get events for an organizer, sorted by time". List
  them **before** designing the table.
- **Design procedure:**
  1. List the access patterns (inputs → outputs, sort order, frequency).
  2. Pick the base table's partition key (and sort key) to serve the most important pattern with `load`/`query`.
  3. For each pattern the base key can't serve, add a GSI whose partition key is the lookup attribute and whose sort key
     is the ordering or range attribute.
- **GSI:** a separately maintained copy of (some of) the table's items, keyed differently. Queried with
  `.withIndexName("…")`.
  - **Projection:** which attributes are copied into the index: `KEYS_ONLY`, `INCLUDE` (a list), or `ALL`. More
    attributes means more storage and write cost, but no second lookup.
  - **Eventually consistent only:** an index lags the table slightly, so GSI queries require `.withConsistentRead(false)`.
  - **Backfill:** adding a GSI to an existing table builds it in the background.
  - GSI keys need not be unique. Many items can share a GSI partition key.
- **Mapper annotations:** `@DynamoDBIndexHashKey(globalSecondaryIndexName = …)` and
  `@DynamoDBIndexRangeKey(globalSecondaryIndexNames = {…})`. The index itself is defined in the CloudFormation template
  (`GlobalSecondaryIndexes` → `IndexName`, `KeySchema`, `Projection`).
- *(LSI, the local secondary index, shares the partition key with a different sort key and must be created with the
  table. The boot camp uses GSIs only.)*

## Mental model
A GSI is a **second phone book for the same people, sorted by a different field**. The main book is sorted by last name
(the base key). The GSI is sorted by street (the index key). Every time someone moves, *both* books get updated, a little
later for the second one. Projection decides whether the second book lists full entries or just names and page numbers.

## Minimal example
*Access patterns for a library:* (1) get a book by ISBN; (2) list a member's loans, newest first; (3) list all loans of a
book.
```yaml
# Loans table: base key serves pattern 2, GSI serves pattern 3
KeySchema:
  - { AttributeName: memberId, KeyType: HASH }
  - { AttributeName: loanDate, KeyType: RANGE }
GlobalSecondaryIndexes:
  - IndexName: LoansByIsbnIndex
    KeySchema:
      - { AttributeName: isbn, KeyType: HASH }
      - { AttributeName: loanDate, KeyType: RANGE }
    Projection: { ProjectionType: ALL }
```
```java
@DynamoDBIndexHashKey(globalSecondaryIndexName = "LoansByIsbnIndex", attributeName = "isbn")
public String getIsbn() { return isbn; }

Map<String, AttributeValue> vals = Map.of(":isbn", new AttributeValue().withS(isbn));
DynamoDBQueryExpression<Loan> q = new DynamoDBQueryExpression<Loan>()
        .withIndexName("LoansByIsbnIndex")
        .withConsistentRead(false)                               // required for GSIs
        .withKeyConditionExpression("isbn = :isbn")
        .withExpressionAttributeValues(vals);
List<Loan> loans = mapper.query(Loan.class, q);
```

## When to use it
- Every recurring read that isn't by the base key. Add a GSI instead of scanning.
- Range or sort needs on a non-key attribute ("matches between two dates for a team").

## When NOT to use it / alternatives
- Rare admin or reporting queries over the whole table: an occasional scan or an export may be cheaper than maintaining an
  index on every write.
- Patterns that need strong consistency right after a write: read from the base table.
- Many unrelated ad-hoc queries suggest DynamoDB may be the wrong store (consider SQL).

## Common mistakes
- Designing the table from the *entity* ("an Event has these fields") instead of the *access patterns*.
- Querying a GSI with `withConsistentRead(true)`, which throws an exception.
- Forgetting to add the GSI to the template (or forgetting to `update-stack`), so the code fails with "index not found".
- `KEYS_ONLY` projection followed by reading non-key attributes, which come back null.
- Choosing a low-cardinality GSI partition key (e.g. `status` with 2 values), which puts all the load on a few partitions.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 13 DynamoDBIndexDesign/LittleLeague**: `Match` declares `HOME_TEAM_MATCHES_INDEX` and
  `AWAY_TEAM_MATCHES_INDEX` ("PARTICIPANTS: Add annotations as necessary to map this POJO"). `MatchDao.getHomeMatchesForTeam`
  ("use DynamoDBMapper's query method to retrieve all home games for the given team in the given date range") uses
  `homeTeam = :homeTeam and matchDate between :matchDateStart and :matchDateEnd` with `.withConsistentRead(false)`.
  The GSIs are defined in `match_table.yaml`.
- [ACTIVITY] **ATA 13 DynamoDBTableDesign/IceCreamParlor**: designing tables from the ice cream domain (it also continues
  the lambda phases, "PHASE 4: provide Supplier to prepareIceCream()").
- [ACTIVITY] **ATA 13 GroupWork/KenzieEventPlanner**: Phase 1 "I planned what??" has you answer `gsiDesign.txt` for
  `GetEventsForOrganizer` (table, why the base table can't serve it, GSI partition/sort key, INCLUDE vs ALL). The
  checked-in answers: partition key `organizerId`, sort key `time`, projection `ALL`. Phase 2 adds `EventsByOrganizerIndex`
  to `events_table.yaml` and runs `update-stack` ([infrastructure](infrastructure.md)). Phase 3: "replace this stub with a
  query to your new index".
  **Flags (source):** the README says to update the template "according to your design from Phase 2", but the design is
  done in Phase 1. It points to `src/main/java/com/amazon/ata/dynamodbindexdesignandusage/classroom/resources/gsiDesign.txt`,
  while the actual file is `src/main/java/com/kenzie/eventplanner/resources/gsiDesign.txt` (leftover upstream path). It
  also cites "RDE workflow" checks that aren't available. Three handler classes share the Javadoc "Handles requests to get
  an event by ID." (copy-paste). The checked-in `gsiDesign.txt` holds the answered questions followed by a second, blank
  copy of the template. A `bin/` build-output folder is committed.
- *Bridge B09:* scan vs query is [big-o](big-o.md) applied to a database: O(table) vs O(matches).

## Check yourself
1. Why must you list access patterns before choosing keys?
2. Why can't the base `Events` table (keyed by `eventId`) serve "events by organizer" with a query?
3. What's the tradeoff between `INCLUDE` and `ALL` projection?
4. Why must GSI queries be eventually consistent?
5. You added a GSI to the Java annotations, but queries fail with "index not found". What did you forget?

<details><summary>Answers</summary>

1. In DynamoDB only key-based reads are efficient, so the keys must be chosen to serve the reads you'll actually make.
2. A query needs the partition key value. The base table is partitioned by `eventId`, not `organizerId`, so only a scan
   could find them.
3. `INCLUDE` stores and writes less but may require a second lookup for missing attributes. `ALL` costs more storage and
   write capacity but answers everything from the index.
4. The index is updated asynchronously after the base table write, so it can lag briefly.
5. Adding the index to the CloudFormation template and applying it with `update-stack`.
</details>
