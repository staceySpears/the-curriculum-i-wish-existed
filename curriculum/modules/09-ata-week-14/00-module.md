---
repo: ata-week-14
activity: DynamoDBScan/ClothingStore, DynamoDBScan/Grocery, DynamoDBScan/IceCream, Serialization/Order, StacksAndQueues/PalindromeChecker, StacksAndQueues/Playlist, StacksAndQueues/SentenceBuilder, GroupWork/KenzieJavaCompiler
concepts: [C77, C78, C79, C80, C81, C15, C16, C56, C69, C70, C57, C31, C97, C39]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# 09 — DynamoDB scan, serialization, stacks and queues

**Source repo:** `ata-week-14` · **Kind:** activities (7) + group work · **Prerequisites:** 08

## Why this module exists
[ADDED] Two threads meet here. The first is persistence: your objects now live in a real cloud database, so you need to know how they get there (DynamoDBMapper + JSON converters) and what reading them costs (scan). The second is the two simplest ordered collections, stacks and queues, and the classic problem they solve: matching brackets.

## Read first (pre-lessons)
- [dynamodb](../../concepts/dynamodb.md) — tables, items, keys, `DynamoDBMapper` annotations, load/query/scan, pagination
- [infrastructure](../../concepts/infrastructure.md) — CloudFormation templates and the `aws` CLI commands in the README
- [stacks-and-queues](../../concepts/stacks-and-queues.md) — LIFO vs FIFO, `Deque`, `Queue`, why `Stack` is legacy

**Module-local lessons:**
- [Filter expressions](01-pre-filter-expressions.md) — ClothingStore and IceCream Phase 1 use `withFilterExpression`
- [Stack-based matching](01-pre-stack-based-matching.md) — KenzieJavaCompiler is balanced-brace checking

## Revisit
- [http-and-json](../../concepts/http-and-json.md) — the Jackson section: `ObjectMapper`, `writeValueAsString`, `readValue`
- [exceptions](../../concepts/exceptions.md) — wrapping checked `JsonProcessingException` in an unchecked domain exception
- [dates-and-ids](../../concepts/dates-and-ids.md) — `ZonedDateTime` stored as a String
- [dtos-and-models](../../concepts/dtos-and-models.md) — the converters section

## The activity
[ACTIVITY]
- **DynamoDBScan/ClothingStore**: `ClothingDao.scanByClothingType`, "Use the scan() method to retrieve all the items from the ClothingStore table that have a given clothing type." The runner "Should print the following: [SH_1248, SH_2345, SH_4872, SH_7845]".
- **DynamoDBScan/Grocery**: `FoodItemDao.scanFoodItemsWithLimit(exclusiveStartKey, limit)`, "Uses the scanPage() method…". The runner "makes three scan calls to show the effects of using the LastEvaluatedKey."
- **DynamoDBScan/IceCream** (Phases 0–3): an Ice Cream Parlor service with Dagger wiring. Phase 1: `ReceiptDAO.getSalesBetweenDates` (scan with a `between` filter). Phase 2: `getReceiptsPaginated(limit, exclusiveStartKey)`. Phase 3: `SundaeConverter`, "Converts list of Sundae objects to list of Strings…" (a `DynamoDBTypeConverter` that stores sundaes as JSON). Extension: `LambdaLists`.
- **Serialization/Order**: `OrderSerializer.toJSON` / `toOrder` with Jackson, throwing `OrderSerializationException`. One test builds a self-referencing object: "A bit convoluted, but causes a stack overflow due to infinite recursion due to self-reference".
- **StacksAndQueues/PalindromeChecker**: `isPalindrome(Queue<Integer> q)`; tests include `…_doesNotDestroyInputQueue`.
- **StacksAndQueues/Playlist**: `Playlist` backed by a `Queue<Song>`; `MusicPlayerApp` asks "What happens if the queue is empty?"
- **StacksAndQueues/SentenceBuilder**: `addWord`, `undo`, `getSentenceWords` on a `Stack<String>`.
- **GroupWork/KenzieJavaCompiler**: "A compiler for Amazon's version of Java. The first check the compiler will make is if the curly braces in the provided Java file are balanced." `BalancedCurlyBraceValidator.check` plus a debug-printing extension; resource files `ValidClass.java`, `InvalidClassWithExtraLeftBrace.java`, ….

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew dynamodbscan-clothingstore-test` per the repo README. Others: `dynamodbscan-grocery-test`, `dynamodbscan-icecream-test-phase-0` … `-phase-3` and `dynamodbscan-icecream-all-tests`, `serialization-order-test`, `stacksandqueues-palindromechecker-test`, `stacksandqueues-playlist-test`, `stacksandqueues-sentencebuilder-test`, `balanced-curlybracevalidator-test`, `balanced-curlybracevalidator-extension-test`, `kenzie-javafile-compiler-test`. Needs an AWS account with credentials configured (`aws configure`) — these activities talk to real DynamoDB tables. Create each table first with the `aws cloudformation create-stack … --template-body file://…/template.yaml` and `aws dynamodb batch-write-item --request-items file://…/seeddata.json` commands in the repo README, then run the tests. Delete the stacks afterwards (`aws cloudformation delete-stack --stack-name …`) so you aren't billed. The stacks/queues and compiler activities need no AWS. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] Scan reads **every item** in the table and applies the filter afterwards, so you pay for everything read, not everything returned. That's why every scan activity here is paired with pagination: `Limit` caps how many items one call *evaluates*, and `LastEvaluatedKey` → `ExclusiveStartKey` resumes. A page can come back with fewer than `Limit` results (even zero) when a filter is applied, and still have more pages. For stacks and queues, prefer `Deque<T> d = new ArrayDeque<>()` in new code. The repos use `Stack` and `LinkedList`, which work fine but are older APIs.

## Flags in the source
- `LambdaLists.java` says to "make the tests in `LambdaListsTests` pass"; no such test file exists (flag 5).
- `ReceiptDAO.getReceiptsPaginated` Javadoc: "At least limit number of records will be retrieved". `Limit` is an upper bound on items evaluated, so it should say *at most* (flag 40).
- PalindromeChecker uses raw `new LinkedList()` (flag 32).
- KenzieJavaCompiler: the checked-in learner `check()` pushes every non-closing character onto a raw `Stack`, so real files always report unbalanced (flag 33). `//CodeCite: webrewrite.com`.
- Several DAOs keep `//TODO: replace the below code` above completed code; the TODO is stale, not unfinished work.

## After you finish
- [DynamoDBScan/ClothingStore](02-debrief-clothing-store.md)
- [DynamoDBScan/Grocery](02-debrief-grocery.md)
- [DynamoDBScan/IceCream](02-debrief-ice-cream-scan.md)
- [Serialization/Order](02-debrief-order-serialization.md)
- [StacksAndQueues/PalindromeChecker](02-debrief-palindrome-checker.md)
- [StacksAndQueues/Playlist](02-debrief-playlist.md)
- [StacksAndQueues/SentenceBuilder](02-debrief-sentence-builder.md)
- [GroupWork/KenzieJavaCompiler](02-debrief-kenzie-java-compiler.md)
