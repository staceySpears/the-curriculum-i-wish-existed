---
repo: all (21 Kenzie ATA repositories)
activity: all
concepts: n/a
gap_types: n/a
status: draft
---

# Phase 1 — Inventory

[ADDED] Flat, ordered map of every activity in the Kenzie ATA repositories. Nothing here is curriculum yet; it is the
ledger the curriculum must reconcile against (every row below must end up with a pre-lesson and a debrief).

## How to read this

- **Module order is PROPOSED, not confirmed.** Repos are ordered by week number; the six non-week repos (unit projects,
  code puzzles, LBC, capstone) are slotted where their technology first appears. See [open questions](#open-questions).
- **Instructions column:**
  - `md` — a markdown file checked into the repo explains the task (primary source).
  - `code` — instructions exist only as Javadoc / `PARTICIPANTS:` / `TODO` / `PHASE n:` comments in starter code.
  - `tests` — no prose at all; the task is only inferable from test names.
  - Root `README.md` files are gradle-command lists only ("Follow the instructions on lms.kenzie.academy") and are
    **not** counted as instructions.
- **These repos contain your completed work**, not pristine starters. Where your solution replaced a `TODO`, the original
  instruction may be gone. Purposes below were reconstructed from surviving comments, Javadoc, and test names.
- **Vocabulary is preserved** exactly as the repos use it: *Activity*, *DAO*, *Phase*, *PARTICIPANTS*, *completion
  tests*, *Group Work / Group Activity*, *I Do / We Do / You Do*.

## Summary

| # | Repo | Activities | With md instructions |
|---|---|---|---|
| 01 | ata-week-1 | 1 | 1 |
| 02 | ata-week-2 | 3 | 1 |
| 03 | ata-week-4 | 4 | 0 |
| 04 | ata-week-5 | 3 | 0 |
| 05 | ata-week-7 | 5 | 1 (hints only) |
| 06 | ata-week-8 | 4 | 0 |
| 07 | ata-unit-two-project | 1 (7 tasks) | 0 |
| 08 | ata-week-12 | 3 | 0 |
| 09 | ata-week-14 | 8 | 0 |
| 10 | ata-code-puzzles-set-one | 7 | 0 |
| 11 | ata-unit-three-project | 1 (≥5 tasks) | 0 |
| 12 | ata-week-16 | 7 | 0 |
| 13 | ata-week-17 | 4 | 1 |
| 14 | ata-week-20 | 1 | 1 (template) |
| 15 | ata-unit-four-project | 1 (≥5 tasks) | 0 |
| 16 | ata-lbc-project (team) | 1 | 0 |
| 17 | ata-week-25 | 6 | 0 |
| 18 | ata-code-puzzles-set-two | 6 | 0 |
| 19 | ata-week-28 | 2 | 0 |
| 20 | ata-unit-five-project | 1 (4 tasks) | 0 |
| 21 | ata-capstone-project (team) | 1 | 0 |
| | **Total** | **71** | **6** |

**Missing weeks:** no repos exist for weeks 3, 6, 9–11, 13, 15, 18–19, 21–24, 26–27. The curriculum cannot map what
isn't there; Module numbers therefore don't equal week numbers.

## Inventory table

| Mod | Repo | Activity (path) | One-line purpose | Instr. |
|---|---|---|---|---|
| 01 | ata-week-1 | ExecutingTests/ShoppingCart | Write a test plan (`shopping_cart_test_cases.md`) and turn it into hand-rolled `main()`-driven tests for `ShoppingCart.addItem/updateQuantity`. | md |
| 02 | ata-week-2 | Debugging/WordAnalyzer | Use a debugger to find and fix logic bugs in `WordAnalyzer` (repeated/multiple chars, repeated groups) until its console test passes. | code |
| 02 | ata-week-2 | UnitTesting/KenzieMath | Convert to JUnit: write `@Test`s for `KenzieAddition`, `TextTruncator`, and `KenzieMath.average` from `test_cases.md` (incl. exception cases). | md |
| 02 | ata-week-2 | GroupWork/SubscribeAndSave | Team: read a layered (Service → DAO → FileStorage) app with a CLI debug utility; make its tests pass. | tests |
| 03 | ata-week-4 | Comparable/UserPageVisit | Implement `compareTo` (userId, then page) consistent with `equals`, then sort/group visits for aggregation. | code |
| 03 | ata-week-4 | GroupActivity/BigSpender | Team: implement `Comparable`/`Comparator` on AWS-spend types and sort customer spend reports (class diagram provided). | code |
| 03 | ata-week-4 | Lists/ItineraryList | Implement an `Itinerary` backed by a `List<Destination>` (add/remove/get, derived lists, totals, index errors). | code |
| 03 | ata-week-4 | StringBuilder/ATAStringBuilder | Build your own mutable char sequence (`append/insert/charAt/setCharAt/deleteCharAt/substring`) with bounds checks; 2 extensions. | code |
| 04 | ata-week-5 | GroupWork/ShoppingAdvisor | Team: extend an abstract `ShoppingAdviserWidget` with `EditorialAdviserWidget`, update the PlantUML class diagram, use polymorphism in the renderer (Phases 0–3). | code |
| 04 | ata-week-5 | Inheritance/FlowerGarden | Override `equals`/`hashCode` across `Flower` → `SymbolicFlower` so catalog search works for subclass instances (Phases 0–2). | tests |
| 04 | ata-week-5 | Inheritance/VisitorLogs | Create `Visit` subclasses (Amazon/Zappos/Test) that override visualization methods; return them from `VisitFactory`. | code |
| 05 | ata-week-7 | HandlingExceptions/Bank | Implement deposit/withdraw/transfer with custom checked exceptions (`InvalidInput`, `InsufficientFunds`) and a `Validator`. | code |
| 05 | ata-week-7 | HandlingExceptions/Cookies | Implement `CookiePackager`/`ProductionLine`: catch size exceptions (→ crumble), propagate allergen exceptions, wrap into `CookieProductionException`. | md (hints) |
| 05 | ata-week-7 | Mocks/Portfolio | Use Mockito to isolate `PortfolioManager` from `StockExchangeClient`; also test `Portfolio` encapsulation (defensive copies). | tests |
| 05 | ata-week-7 | Mocks/Subscription | Fill `TODO`s: replace real DAOs with `@Mock`/`@InjectMocks`, stub with `when(...)`, assert interactions with `verify(...)`. | code |
| 05 | ata-week-7 | GroupWork/RackMonitor | Team: unit-test `RackMonitor` with mocks for Wingnut/Warranty clients; exception translation and incident de-duplication. | tests |
| 06 | ata-week-8 | Statics/Fulfillment | Make `Box.validateBoxDimensions` a `public static` validator that throws a custom exception (tests introspect the modifier). | tests |
| 06 | ata-week-8 | Statics/Restaurant | Build a non-instantiable utility class (`StringValidator`, private constructor, static methods + constants). | code |
| 06 | ata-week-8 | Statics/ShippingBoxes | `TrackedBox`: combine an instance id with a statically generated UUID tracking id. | tests |
| 06 | ata-week-8 | GroupActivity/AmazonScout | Team: generate a round-trip route by reversing a list of `NavigationStep` enums. | tests |
| 07 | ata-unit-two-project | (whole project) | Tasks 1–7 on an IAM/HR/warehouse system: AWS-Lambda-style handlers, Services, `Employee extends User`, custom exceptions, logging, role checks. | code (TASK_n) |
| 08 | ata-week-12 | Recursion/Countdown | Recursive countdown string **and** recursive binary-search "magic index" (README lists MagicIndex as separate; it lives here). | code |
| 08 | ata-week-12 | Recursion/LinkedList | Write recursive `sum/reverse/size/contains/max/get/equals/hashCode` on a hand-rolled singly-linked list (8 phased tasks). | code |
| 08 | (README only) | Recursion/MagicIndex | Listed in README with its own gradle task; code is inside Countdown. Mapped as a sub-activity of Countdown. | — |
| 09 | ata-week-14 | DynamoDBScan/ClothingStore | Replace a stub with a DynamoDB `scan` + filter expression (`DynamoDBMapper`) on a CloudFormation-provisioned table. | code |
| 09 | ata-week-14 | DynamoDBScan/Grocery | Paginated scan: use `Limit` and `ExclusiveStartKey`/`LastEvaluatedKey`. | code |
| 09 | ata-week-14 | DynamoDBScan/IceCream | Multi-phase: scan receipts by time window, paginate, store sundaes via custom converters (Phases 0–3). Contains an orphaned `LambdaLists` extension. | code |
| 09 | ata-week-14 | Serialization/Order | Implement `toJSON`/`toOrder` with Jackson `ObjectMapper`, wrapping failures in `OrderSerializationException`. | code |
| 09 | ata-week-14 | StacksAndQueues/PalindromeChecker | Use a stack + queue to check palindromes **without destroying** the input queue. | tests |
| 09 | ata-week-14 | StacksAndQueues/Playlist | Implement a FIFO playlist with a `Queue<Song>`. | code |
| 09 | ata-week-14 | StacksAndQueues/SentenceBuilder | Implement add-word / undo with a `Stack`. | tests |
| 09 | ata-week-14 | GroupWork/KenzieJavaCompiler | Team: balanced-curly-brace validator with a stack; extension adds debug tracing. | code |
| 10 | ata-code-puzzles-set-one | GettingStarted/BalancedParens | Apply the "problem-solving framework" via I Do / We Do / You Do variants of balanced parentheses. | code |
| 10 | ata-code-puzzles-set-one | GettingStarted/Coins | Pair-sum: does any pair sum to a balance? find all pairs. | code |
| 10 | ata-code-puzzles-set-one | BreadthFirstSearch/MazeRunner | BFS on a grid graph: closest exit, then shortest path (parent tracking). | code |
| 10 | ata-code-puzzles-set-one | BreadthFirstSearch/CountingIslands | Count connected components in a grid (8-directional) with BFS. | code |
| 10 | ata-code-puzzles-set-one | BreadthFirstSearch/WordSearch | Count the ways each word can be spelled by walking adjacent grid letters (BFS/path search). | code |
| 10 | ata-code-puzzles-set-one | ExpandingWindow/KRepeatingElements | Longest substring where every char appears ≥ k times. | code |
| 10 | ata-code-puzzles-set-one | ExpandingWindow/MinimumWindow | Minimum window substring containing all chars of `t`. | code |
| 11 | ata-unit-three-project | (whole project) | Expense-tracking service on AWS Lambda + DynamoDB; Dagger DI (`@Module`/`@Component`), converters, integration tests (tasks verified by introspection tests). | tests |
| 12 | ata-week-16 | InMemoryCaching/Orders | Wrap a DAO with a Guava `LoadingCache` (cache-aside, read-through). | code |
| 12 | ata-week-16 | InMemoryCaching/KenzieGaming | Caching DAO with a composite cache key class (`equals`/`hashCode`), unit + integration tests; observe stale reads. | code |
| 12 | ata-week-16 | LambdaExpressions/PriceManager | Pass `Function<BigDecimal,BigDecimal>` lambdas to compute taxes/fees. | code |
| 12 | ata-week-16 | LambdaExpressions/NumberGenerator | Implement `Supplier<Integer>` with a lambda; method reference. | code |
| 12 | ata-week-16 | LambdaExpressions/CustomerManager | `List.forEach` with a `Consumer` lambda. | code |
| 12 | ata-week-16 | LambdaExpressions/ShippingHelper | `List.removeIf` with a `Predicate` lambda. | code |
| 12 | ata-week-16 | GroupActivity/IceCream | Team: `removeIf`, `forEach`, `map` on the Ice Cream Parlor service (Phases 0–3). **Near-duplicate** of Mod 13 IceCreamParlor Phases 1–3. | code |
| 13 | ata-week-17 | APIDesign/VideoContentService | Design REST endpoints in a Spring `@RestController` (`ShowController`): request/response models, GET/POST shows & episodes. | code |
| 13 | ata-week-17 | DynamoDBIndexDesign/LittleLeague | Annotate a model for GSIs and replace scans with `query` on home/away indexes (Phases 0–3). | code |
| 13 | ata-week-17 | DynamoDBTableDesign/IceCreamParlor | Write table designs (`*-tabledesign.txt`) + CloudFormation; then lambdas (`removeIf/forEach/map/Supplier`) across Phases 0–4. | code |
| 13 | ata-week-17 | GroupWork/KenzieEventPlanner | Team: design a GSI (`gsiDesign.txt`), add it via CloudFormation, query it; extension replaces a scan. | md |
| 14 | ata-week-20 | (whole repo: Application, UserSystem, IntegrationTests) | Write an integration test plan (`IntegrationTestPlan.md`) and MockMvc integration tests for a Spring comment app against real DynamoDB. | md (template) |
| 15 | ata-unit-four-project | (whole project) | Concert ticket system (Spring Boot + DynamoDB): controllers, services, caching, async reservation closing via `ExecutorService`, metrics. | code (Task n) |
| 16 | ata-lbc-project (team) | (whole project) | "Learn and Be Curious" team project: Spring Boot book service + frontend on the Kenzie template. | none |
| 17 | ata-week-25 | Streams/FileValidator | Same pipeline twice: loop version and `Stream` version (`map/filter/sorted/collect`). | code |
| 17 | ata-week-25 | Streams/ListProcessing | Filter/sort/submit file lists with streams; handle null/empty input. | code |
| 17 | ata-week-25 | Streams/Drills | Five drill sets: stream ops, collectors (`groupingBy`, `counting`, `averaging`), loop→stream conversion, `Optional` chains, transaction questions. | code |
| 17 | ata-week-25 | Optionals/ProductInventory | Return `Optional`/empty collections instead of null, with mocked `ProductUtility`. | code |
| 17 | ata-week-25 | Optionals/Publisher | Refactor a null-check chain (`nullchecks` pkg) to `Optional` returns + `flatMap/map/orElse` (`optionals` pkg), Phases 0–2. | code |
| 17 | ata-week-25 | Groupwork (ProductPage) | Team: "code golf" — reimplement product-page methods with streams/Optionals under a token "par". | code |
| 18 | ata-code-puzzles-set-two | Greedy/Backpacking | Max snacks under a weight limit (sort by weight, take greedily). | code |
| 18 | ata-code-puzzles-set-two | Greedy/MeetingRoom | Max non-overlapping meetings (sort by end time). | code |
| 18 | ata-code-puzzles-set-two | SlidingWindow/DistinctElements | Distinct-count for every window of size k. | code |
| 18 | ata-code-puzzles-set-two | SlidingWindow/MinimumSumSubset | Minimum sum of any contiguous window of size k. | code |
| 18 | ata-code-puzzles-set-two | TwoPointer/ContainerWithMostWater | Max area between two lines, pointers moving inward. | code |
| 18 | ata-code-puzzles-set-two | TwoPointer/ThreeSum | All unique triplets summing to 0 (sort + two pointers). | code |
| 19 | ata-week-28 | AdvancedCaching/Leaderboard | Implement a Redis `CacheClient` (Jedis: set with TTL, get as `Optional`, invalidate) and a caching DAO (5-min TTL). | code |
| 19 | ata-week-28 | AdvancedCaching/GoodReads | Distributed cache for goal progress with explicit **invalidation** on writes (Phases 0, 2, 4). | code |
| 20 | ata-unit-five-project | (whole project) | Referral service: Spring app + AWS Lambda service + client; Redis caching DAO, `ExecutorService` leaderboard, DAO interfaces (Tasks 1–4). | code (Task n) |
| 21 | ata-capstone-project (team) | (whole project) | Team capstone on the full template: Spring app, Lambda service + Java client, DynamoDB, caching, frontend, CI/CD pipeline. | none |

## Checked-in markdown (primary sources), summarized

| File | Summary |
|---|---|
| `ata-week-1/shopping_cart_test_cases.md` | Defines the house test-case standard: `methodUnderTest_testCondition_expectedBehavior` naming, GIVEN (bulleted preconditions) / WHEN (numbered actions) / THEN (bulleted verifications); cover happy path **and** edge cases (null, empty, zero, negative, off-by-one). Includes worked examples for `addItem`/`updateQuantity`. The single most explanatory file in the repos. |
| `ata-week-2/.../math/test_cases.md` | Same format; minimum vs extension test cases for `KenzieMath.average`, including null/empty → `IllegalArgumentException` and overflow → `ArithmeticException`. |
| `ata-week-7/.../cookies/hints/hint01.md`, `hint02.md` | Pseudocode for `CookiePackager.addCookie`: inspect, divert size failures to crumble, find-or-create last box. |
| `ata-week-17/.../eventplanner/README.md` | Full activity write-up (originally Amazon-internal): Activity–DAO–DynamoDBMapper pattern, Phases 0–3 + Extra, why a scan is slow, GSI vs scan cost tradeoff, projection (`INCLUDE` vs `ALL`), CloudFormation update workflow and troubleshooting. |
| `ata-week-17/.../resources/gsiDesign.txt` | Question set for designing the `GetEventsForOrganizer` GSI (your answers filled in). |
| `ata-week-17/.../resources/*-tabledesign.txt` | Your table designs for Cartons / Receipts / Recipes (keys + attribute types). |
| `ata-week-20/IntegrationTestPlan.md` | Template: per use case, test name, acceptance criteria, endpoint, GIVEN/WHEN/THEN, cleanup (your answers partially filled in). |
| PlantUML (`*.puml`) in weeks 4, 5, 7, 16, 17, unit-two | Class diagrams. Treated as artifacts, not instructions; ShoppingAdvisor Phase 1 tests check the diagram. |

## Flags (found, not fixed)

[ADDED] Per the source-material rules these are reported, not silently corrected.

1. `ata-week-1/README.md` — ShoppingCart gradle task is described as "Run Unit Tests for the WordAnalyzer" (copy-paste).
2. `ata-week-4/README.md` — StringBuilder task described as "Run the SubscribeAndSave CLI" (copy-paste).
3. `ata-week-5/README.md` — FlowerGarden command missing its opening backtick.
4. `ata-week-12/README.md` — MagicIndex listed as its own activity; code lives in `Recursion/Countdown`.
5. `ata-week-14` and `ata-week-17` — `LambdaLists.java` says "make the tests in `LambdaListsTests` pass"; no such test file exists in either repo.
6. `ata-week-17/.../eventplanner/README.md` — references Amazon-internal tools (RDE workflows, Conduit, `ada`, tiny.amazon.com) and `com/amazon/ata` paths that don't exist in this repo; Phase 2 says "according to your design from Phase 2" (should be Phase 1).
7. `ata-week-17/.../VideoContentServiceApplication.java` — Javadoc copied from the SubscribeAndSave "SNS MLP" app.
8. `ata-week-20/.../UserDao.java` and `ata-week-28/.../ReadingGoal.java`, `ReadingLog.java` — Javadoc describes the wrong entity ("Match objects", "Represents a group").
9. `ata-week-25/Groupwork` and `ata-week-28/.../CachingLeaderboardFunctionalTest` — reference Amazon-internal URLs / "RDE workflow only".
10. `ata-week-2/.../test_cases.md` names `average_ofNullArray_throwsIllegalArgumentException`; the test is `..._throwIllegalArgumentException`.
11. Redundancy: Mod 12 `GroupActivity/IceCream` ≈ Mod 13 `IceCreamParlor` Phases 1–3 (same service, same three lambda tasks).
12. Two repos (`ata-lbc-project-syedTshah22`, `ata-capstone-project-andrisr`) are team repos owned by teammates; content may not be all yours.

## Open questions

Blocking Phase 4 ordering (see the main hand-off reply):

- Placement of `code-puzzles-set-one/two`, `lbc-project`, and each unit project relative to the weeks.
- Whether the non-ATA Kenzie repos in your account (`intro-*`, `datastruct-*`, `design-*`, `realworld-*`,
  `foundations-capstone`, `hello-world`) are a prerequisite "Foundations" track that should be Module 00.
