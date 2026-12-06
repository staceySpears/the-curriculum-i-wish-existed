---
repo: all (29 Kenzie Foundations + 21 Kenzie ATA repositories)
activity: all
concepts: n/a
gap_types: n/a
status: draft
---

# Phase 1 — Inventory

[ADDED] Flat, ordered map of every activity in the Kenzie Foundations (F01–F29) and ATA (01–21) repositories. Nothing here is curriculum yet; it is the
ledger the curriculum must reconcile against (every row below must end up with a pre-lesson and a debrief).

## How to read this

- **Module order — confirmed by you:** Foundations track first (F01–F29), then ATA (01–21). ATA repos are ordered by
  week number; the six non-week repos (unit projects, code puzzles, LBC, capstone) are slotted where their technology
  first appears. **The order *inside* Foundations is inferred** from repo prefixes (`intro` → `datastruct` → `design` →
  `realworld` → capstone) and from each repo referring back to earlier ones (e.g. Methods: "In previous activities in
  this unit, a displayArray() method was provided"). No repo states its own sequence number.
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

### Foundations track (prerequisite; one activity per repo)

| # | Repo | Kind | Build | Instr. |
|---|---|---|---|---|
| F01 | hello-world | assessment | bare `Main.java` (IntelliJ) | code |
| F02 | intro-activity-variables-and-numbers | activity | IntelliJ `src/` | code |
| F03 | intro-activity-conditionals | activity | IntelliJ | code |
| F04 | intro-assessment-decision-making | assessment (3 programs) | IntelliJ | code |
| F05 | intro-activity-arrays | activity | IntelliJ | code |
| F06 | intro-activity-while-loops | activity | IntelliJ | code |
| F07 | intro-activity-for-loops | activity | IntelliJ | code |
| F08 | intro-assessment-programming-logic | assessment | IntelliJ | code |
| F09 | intro-activity-methods | activity | IntelliJ | code |
| F10 | intro-assessment-iterating | assessment | IntelliJ | code (method names only) |
| F11 | intro-activity-mad-libs | activity | IntelliJ | **none** |
| F12 | intro-activity-manipulating-strings | activity | IntelliJ | code |
| F13 | datastruct-activity-modifying-arrays | activity | Gradle + JUnit | code + tests |
| F14 | datastruct-activity-creating-classes | activity | Gradle + JUnit | code + tests |
| F15 | datastruct-assessment-classes | assessment | Gradle + JUnit | code + tests |
| F16 | datastruct-activity-dynamic-strings | activity | Gradle + JUnit | code + tests |
| F17 | datastruct-activity-dynamic-arrays | activity | Gradle + JUnit | code + tests |
| F18 | datastruct-assessment-dynamic-lists | assessment | Gradle + JUnit | code + tests |
| F19 | design-activity-oop-abstraction | activity | Gradle + JUnit | tests |
| F20 | design-activity-oop-statics-constants | activity | Gradle + JUnit | code + tests |
| F21 | design-assessment-oop | assessment | Gradle + JUnit | code + tests |
| F22 | design-activity-package-interfaces | activity | Gradle + JUnit | code + UML png + tests |
| F23 | design-activity-package-architecting | activity | Gradle + JUnit | code + UML png + tests |
| F24 | design-assessment-package | assessment | Gradle + JUnit + Jackson | code + tests |
| F25 | realworld-activity-exceptions | activity | Gradle + JUnit | code + tests |
| F26 | realworld-activity-input-http | activity | Gradle + JUnit + Jackson | code + tests |
| F27 | realworld-assessment-input-output | assessment | Gradle + JUnit + Jackson | code + tests |
| F28 | realworld-assessment-working-with-files | assessment | Gradle + JUnit | code + tests |
| F29 | foundations-capstone | project | Gradle + JUnit + Jackson | code (requirements block) |
| | **Total** | **29** | | |

### ATA track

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
| | **Total** | **70** | **6** |

**Grand total: 99 activities** (29 Foundations + 70 ATA). (An earlier draft said 71/100; the rows have always summed to 70.)

**Missing weeks:** no repos exist for weeks 3, 6, 9–11, 13, 15, 18–19, 21–24, 26–27. The curriculum cannot map what
isn't there; Module numbers therefore don't equal week numbers.

## Inventory table

### Foundations inventory table

Every Foundations README says only "Follow the instructions on lms.kenzie.academy" (or is empty), so `code` below means
numbered exercise comments in `Main.java` with "This should print: …" expected-output lines. These are unusually good
primary sources: the expected output is the spec.

| Mod | Repo | Activity | One-line purpose | Instr. |
|---|---|---|---|---|
| F01 | hello-world | Main | Print "Hello World!" and your name; prove the toolchain runs. | code |
| F02 | intro-activity-variables-and-numbers | Main | 9 exercises: print literals, arithmetic, operator precedence, `int` vs `double`, camelCase naming; expected output listed at bottom. | code |
| F03 | intro-activity-conditionals | Main | `if / else if / else`, `%` for even/odd, compound conditions; "check the most restrictive condition first". | code |
| F04 | intro-assessment-decision-making | LifetimeSupply, FutureAge, TemperatureConversion | Three `Scanner`-driven console programs: compute and format a result from user input; branch on unit `c`/`f`; int vs double division. | code |
| F05 | intro-activity-arrays | Main | Access by index, last element, sum by hand, create/initialize, `length`, update at index. | code |
| F06 | intro-activity-while-loops | Main | 10 `while` katas: count up/down, evens/odds, multiples of 5, fix an infinite loop. | code |
| F07 | intro-activity-for-loops | Main | `for` katas, then over an array: print, filter < 20, product, max, filter ≥ 10 into a new array. | code |
| F08 | intro-assessment-programming-logic | Main | One array → largest, smallest, sum, average (double), evens, odds, divisible by 8. | code |
| F09 | intro-activity-methods | Main | Write `public static` helpers `displayArray`, `convertString`, `countLetter`; call them from katas. | code |
| F10 | intro-assessment-iterating | Main | Text analyzer: prompt for a string, then count vowels/punctuation/letters/words, longest/shortest word, last three words — each in its own method. | code |
| F11 | intro-activity-mad-libs | Main | Only `"Welcome to Mad Libs!"` survives; no instructions, no solution. Presumed: prompt for words with `Scanner`, print a story. | none |
| F12 | intro-activity-manipulating-strings | Main | `substring`, `split`, `indexOf`/`lastIndexOf`, `toCharArray`, for-each counting (case-insensitive). | code |
| F13 | datastruct-activity-modifying-arrays | Main | In-place modify, random fill, filter into a right-sized array (loop twice), sum, replace, in-place reverse with temp; then Apache `ArrayUtils.reverse` / remove last occurrence. | code + tests |
| F14 | datastruct-activity-creating-classes | Dice, Main | Write a `Dice` class (fields + `roll`/`getTotal`), roll 1000 times, re-roll on 1s. | code + tests |
| F15 | datastruct-assessment-classes | Account, Main | `Account` with private fields, overloaded constructors, deposit/withdraw guards; `transferBetween` must leave both accounts unchanged on failure. | code + tests |
| F16 | datastruct-activity-dynamic-strings | Main | `StringBuilder`: construct, `append` (not `+`), `replace` by index, build "A, B, and C." sentence. | code + tests |
| F17 | datastruct-activity-dynamic-arrays | Main | `ArrayList`: create, `size`, `get`, count matches, `set`, `Collections.sort`, to/from `String[]`. | code + tests |
| F18 | datastruct-assessment-dynamic-lists | Main | RSVP console app: loop until blank input, store names in a list, format 1 / 2 / 3+ names with `StringBuilder`. | code + tests |
| F19 | design-activity-oop-abstraction | Clock, ToDoList (+ToDoItem), Wallet | Model three classes from tests: default vs full constructors, getters/setters, invalid values fall back to defaults. | tests |
| F20 | design-activity-oop-statics-constants | Traveler, Hunter, Doctor, Wagon, Main | Wagon-trail simulation: `Hunter`/`Doctor` extend `Traveler`; declare `static final` constants (`HUNT_DAYS`, `MAX_DAYS`, …); casting to call subclass behavior; Parts One and Two. | code + tests |
| F21 | design-assessment-oop | Note, StickyNote, Priority, Main | `enum Priority`; `StickyNote` extends `Note`; override `toString`; static list helpers add/peel/filter active/filter by priority. | code + tests |
| F22 | design-activity-package-interfaces | OrderSystem, Main | Implement a provided UML diagram: interfaces `Customer`, `Payment`; abstract classes `OrderSystem`, `Order`, `Menu`, `MenuItem`. | code + png + tests |
| F23 | design-activity-package-architecting | Game, Main | Design your own UML (blank canvas + given `DealerService`/`CardSetDTO`), then implement abstract `Player`, `CardHand`, `Card`, `Game`, and a `Poker` game. | code + png + tests |
| F24 | design-assessment-package | Logger, BookRequest, LibraryBook, Main | Singleton `Logger`; call an Open Library search through provided HTTP + Jackson code; build `LibraryBook` objects; override `toString`. | code + tests |
| F25 | realworld-activity-exceptions | Main | Fortune/lucky-number menu: wrap loop in try/catch, choose the right exception for `parseInt`, throw `IllegalArgumentException`, define `CustomEmptyStringException extends Exception`; reads `fortunes.txt`. | code + tests |
| F26 | realworld-activity-input-http | ActivityDTO, Main | Build query-string URLs (overloaded `formatURL`), HTTP GET, map JSON → `ActivityDTO` with Jackson, format output, handle "no activity found". | code + tests |
| F27 | realworld-assessment-input-output | FruitDTO, FruitHttpClient, Main | Generate a DTO (nested `Nutritions`), GET a list of fruits by URL variant, serialize a DTO to JSON and PUT it. | code + tests |
| F28 | realworld-assessment-working-with-files | Main | Read a weather CSV, drop header, load a 2-D array; validate week/day input with `NumberFormatException` and custom `InvalidWeekException` / `InvalidDayOfWeekException`. | code + tests |
| F29 | foundations-capstone | Main, CustomHttpClient, Clues/CluesDTO/Category/Game | Open-ended trivia console game: write `sendGET`, deserialize clues JSON, ask 10 random questions, score answers. Requirements block only; "The rest is up to you." | code |

### ATA inventory table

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
| 05 | ata-week-7 | HandlingExceptions/Bank | Implement deposit/withdraw/transfer with custom exceptions (checked `InsufficientFunds`, unchecked `InvalidInput`) and a `Validator`. | code |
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
| `design-activity-package-interfaces/Activity-*.png` | **Foundations primary source.** UML class diagram for the order system: `Customer`, `Payment` (dashed dependency from Order System), `Order System` composes `Menu`, `Menu`/`Order` aggregate `MenuItem`; fields and method signatures with `+`/`-` visibility. |
| `design-activity-package-architecting/Activity-*.png` | **Foundations primary source.** Blank "Create your UML class diagram here" canvas with only `DealerService.deal(int): CardSetDTO` given. The design is yours to produce. |
| `design-*/library.uml` | IntelliJ UML diagram files (binary-ish IDE format); artifacts, not instructions. |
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

Foundations flags:

13. F13 `modifying-arrays` — the test file's exercise numbering disagrees with `Main.java`: tests call Ex1 "fill with random", Ex2 "increment", and Ex8 "return 3 random elements… shuffled in place"; `Main.java` has Ex1 increment, Ex2 random, Ex8 "remove the last occurrence". `Main.java` is treated as authoritative (its expected-output lines match).
14. F17 `dynamic-arrays` — test comment for Ex4 says "Print each element in input"; `Main.java` Ex4 is "count the number of times you find 'Cake'".
15. F06 `while-loops` — odd-numbers kata says "(This should include the number 9, and the number 1…)"; the range is 1–19, so it should say 19.
16. F03 `conditionals` — the fourth exercise reuses the heading "Determining a color" but is about number ranges (copy-paste).
17. F04 `TemperatureConversion` — "print your answer to the browser window" (JavaScript-course remnant; it's the console) and "Step File:" (should be "Step Five").
18. F14 `creating-classes` — "Now, the dice 1000 times again." (missing "roll").
19. F25 `exceptions` — comment says "throw a custom Exception of type CustomWhiteSpaceException"; the class to write and the test use `CustomEmptyStringException`.
20. F15 README title says "Activity … Class Visbility" (typo; repo is an assessment). F21 README is empty; F27/F29 READMEs are title-only.
21. F22 UML shows `Payment` methods as private (`-confirmPayment`, `-printReceipt`) while `OrderSystem.java` says `Payment` is an interface — interface methods are implicitly public. The diagram's visibility marks are wrong for an interface.
22. F11 `mad-libs` has no instructions and no solution; it cannot be mapped beyond its title. Its pre-lesson/debrief will be marked as reconstructed.
23. Several Foundations files contain **your own learner notes** (e.g. "I was only able to complete this by watching the Loom video", "Targeted Session: StringBuilder 11-04-21", attempts left in comments). These are history, not instructions; they are not quoted as instructions.
24. External services the Foundations activities call — `boredapi.com`, `fruityvice.com`, `openlibrary.org`, `jservice.kenzie.academy` — may no longer be online. The debriefs say how to proceed offline using the JSON files checked into the repos (`input.txt`, `demo.txt`, `all_fruits.json`, `clues.json`).

Flags found while writing Phase 5 (same rule: reported, not fixed):

25. `ata-week-2/Debugging/WordAnalyzer` — the checked-in `countRepeatedCharacters` still starts its loop at `i = 1` (the planted bug), so `"aabbcdaaaadcbb"` yields 3, not the expected 4 (hand-traced). Its test Javadoc mentions "the Brazil package" (Amazon-internal build tool).
26. `ata-week-2/UnitTesting/KenzieMath` — Javadoc says "MAX_INTEGER/MIN_INTEGER"; the Java constants are `Integer.MAX_VALUE`/`MIN_VALUE`.
27. `ata-week-4/GroupActivity/BigSpender` — test name typo `compareTo_withEarlierCustomerName_returnsPostiive`.
28. `ata-week-7/Mocks/Subscription` — uses `MockitoAnnotations.initMocks(this)`, deprecated since Mockito 3.4.
29. `ata-unit-two-project` Lambda handlers — leftover comment `// Handler value: example.Handler`; handlers log `System.getenv()` (on Lambda this includes temporary AWS credentials).
30. `ata-unit-three-project/createPipeline.sh` (pattern repeated in P4/P5) — pipeline template fetched from a boot-camp S3 URL that may be gone; `GithubToken` parameter lacks `NoEcho`.
31. `ata-week-12/.../RecursiveMagicIndex.java` — typo "is a an index".
32. `ata-week-14/StacksAndQueues/PalindromeChecker` — raw type `new LinkedList()`.
33. `ata-week-14/GroupWork/KenzieJavaCompiler` — checked-in learner `check()` pushes every non-closing character onto a raw `Stack`, so real files always report unbalanced.
34. `ata-code-puzzles-set-one` — `KRepeatingElements` Javadoc example says `result = aaa` but the method returns `int` (3); the problem isn't solvable by a plain expanding window (needs a per-distinct-count window or divide-and-conquer). Shared `Node` Javadoc says "`TreeNode`".
35. `ata-week-17/GroupWork/KenzieEventPlanner` — three handlers share the Javadoc "Handles requests to get an event by ID."; `gsiDesign.txt` contains the answered questions followed by a second blank copy; a `bin/` build folder is committed.
36. `ata-week-28/AdvancedCaching/GoodReads` — hint `// String key = "books-read::" + "::" + userId + year;` doubles the separator and omits one between `userId` and `year` (collision risk).
37. `ata-code-puzzles-set-two/SlidingWindow/DistinctElements` — "every subset of size k" means contiguous sublist; comment typo `// CodCite:`.
38. `ata-unit-five-project` — checked-in `ReferralService.getReferralLeaderboard()` calls `executor.shutdown()` on the instance's long-lived pool, so a second call would be rejected; exceptions swallowed with `printStackTrace()`.

39. `ata-week-12/Recursion` — checked-in learner state: both `Countdown` methods are still placeholders; in `LinkedList`, `sumRecursive`/`reverseRecursive` assign `this.head = head` (so `sum()` empties the list), `reverseRecursive` returns an empty list, and `size`/`contains`/`max`/`hashCode`/`equals` still throw `UnsupportedOperationException`.
40. `ata-week-14/DynamoDBScan/IceCream` — `ReceiptDAO.getReceiptsPaginated` Javadoc says "At least limit number of records will be retrieved"; `Limit` is an upper bound on items evaluated ("at most").
41. `ata-week-16/LambdaExpressions` — learner `PriceCalculator` discards `priceComputer.apply(price)` and adds the original price; `PriceManager` computes with loops and never calls `calculateTotalPrices` (TODOs unaddressed); `CustomerManager` calls `checkCustomer` twice per customer.
42. `ata-week-17` — learner `ShowController.addEpisode` maps `{showId}`/`{seasonNumber}` in the path but reads them from the body; `seasonNumber` is `String` in `getEpisode`, `Integer` in `getAllEpisodes`. `IceCreamParlor/Receipts-tabledesign.txt` uses `double` for money; `test-results/` committed.
43. `ata-code-puzzles-set-one` — all seven activities' methods are checked in as unimplemented stubs; tests fail as committed.
44. `ata-unit-three-project` — single commit "submission1" is incomplete: `App` lacks `@Module`, `ExpenseServiceComponent` is empty, `addExpenseItemToList`/`removeExpenseItemFromList` are stubs; `TaskThreeTest` and Task 4 integration tests fail as committed.
45. `ata-unit-four-project` — hand-traced: `CloseReservationTask` decides from the queued snapshot's `getTicketPurchased()`, so a ticket bought after it was queued is rewritten as closed and unpurchased once the window passes; `PurchasedTicketService.purchaseTicket` loads before its null check, and an unknown id NPEs. `MetricsRegistryTest` is fully commented out.
46. `ata-lbc-project` (team) — `books_table.yaml` keys on `"ISBN"`; `BookRecord` maps `"isbn"` (case-sensitive mismatch). `getBookByTitle(@PathVariable("title") String author)` misnames its parameter.
47. `ata-week-25` — `FileProcessor.filterDocs` filters on the literal `".txt, .md"`; `ProductInventory.findProductNames()` is commented out while its test calls it (test source won't compile); stubs remain in `StreamDrills`, `TransactionQuestions`, `OptionalDrills`, `CollectingDrills`, and the `optionals/` Publisher.
48. `ata-week-28` — learner GoodReads `getBooksReadInYear` ignores the cache read and never writes, and invalidates key `userId`; Leaderboard `CacheClient.setValue`/`getValue` check `jedis != null` instead of `key == null`.

## Open questions

All resolved:

- **Order:** proposal accepted (Foundations F01–F29, then ATA 01–21 as listed).
- **Scope:** team repos (LBC, capstone) and Foundations repos included.
- **Depth:** teach-from-zero.
- **Format:** plain markdown.
