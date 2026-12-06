---
repo: all
activity: all
concepts: all
gap_types: n/a
status: draft
---

# Phase 2 — Concept inventory

[ADDED] Every distinct concept the activities touch, deduplicated. **T** = the activity exercises it directly (it's
the point of the activity). **A** = the activity silently assumes it (you need it to start, but nothing teaches it).
Activity IDs are `Module.Activity` from [inventory.md](inventory.md) (e.g. `05.Portfolio` = Mod 05, Mocks/Portfolio;
`P2` = unit-two project, `P3`…`P5`, `LBC`, `CAP`). Foundations activities are `F01`…`F29`; their effect on the tables
below is in [G. Foundations](#g-foundations-track) — the A–F tables describe the ATA repos alone, as first inventoried.

The `A` column is the important one: it's the list of things the boot camp expected you to already know.

## A. Tooling and process

| ID | Concept | T (taught by doing) | A (assumed) |
|---|---|---|---|
| C01 | Gradle: running tasks, multi-project builds, `./gradlew <task>` | — | every activity |
| C02 | JUnit 5 (`@Test`, `assertEquals`, `assertTrue`, `@BeforeEach`) | 02.KenzieMath | 03 → CAP |
| C03 | Test-case design: `method_condition_expected` naming, GIVEN/WHEN/THEN | 01.ShoppingCart, 02.KenzieMath, 14 | all later test-writing |
| C04 | Edge cases: null, empty, zero, negative, off-by-one, overflow | 01.ShoppingCart, 02.KenzieMath, 03.ATAStringBuilder, 03.Itinerary | 08.LinkedList, 17.* (null lists) |
| C05 | Asserting exceptions (`assertThrows`) | 02.KenzieMath, 05.Bank | 05.Cookies, 06.Fulfillment, 09.Serialization |
| C06 | Using a debugger (breakpoints, step over/into, watches) | 02.WordAnalyzer | everything after |
| C07 | Reading an unfamiliar multi-class codebase | 02.SubscribeAndSave | P2 → CAP, every Group Work |
| C08 | Mocking with Mockito (`@Mock`, `@InjectMocks`, `when/thenReturn`, `verify`) | 05.Portfolio, 05.Subscription, 05.RackMonitor | 12.KenzieGaming, 17.ProductInventory, 19.Leaderboard, P4, P5 |
| C09 | Unit vs integration tests | 12.KenzieGaming, 14 | 09.IceCream, 13.LittleLeague, 13.EventPlanner, P3–CAP |
| C10 | Introspection (reflection-based) tests — why tests check modifiers/annotations/class names | — | 04.ShoppingAdvisor, 06.Fulfillment, 12.Orders, P3 |
| C11 | UML class diagrams in PlantUML (inheritance, composition, association arrows) | 04.ShoppingAdvisor (Phase 1) | 03.BigSpender, 05.VisitorLogs, 05.RackMonitor, 12.IceCream, 13.IceCreamParlor, P2 |
| C12 | Code coverage (Jacoco) and `@ExcludeFromJacocoGeneratedReport` | — | P2–CAP |
| C13 | Checkstyle (`Utilities/ATACheckstyle`) | — | every repo |
| C14 | Git + GitHub Classroom workflow | — | every repo |
| C15 | Infrastructure as code (CloudFormation templates, stacks, `create/update-stack`) | 13.EventPlanner | 09.*, 12.KenzieGaming, 13.*, 19.GoodReads, P3–CAP |
| C16 | AWS CLI, credentials, regions, Vocareum lab sessions | — | 09 → CAP |
| C17 | CI/CD pipeline (buildspec, CodePipeline, `createPipeline.sh`) | — | 14, P2–CAP |
| C18 | Team roles in Group Work (driver, navigator, recorder) | — | every Group Work/Activity, LBC, CAP |

## B. Java language

| ID | Concept | T | A |
|---|---|---|---|
| C19 | Classes, objects, constructors, fields, methods | — | every activity |
| C20 | Access modifiers and encapsulation | 05.Portfolio (`getStocks` copy) | 01 → CAP |
| C21 | Immutability and defensive copying | 05.Portfolio, 14.PalindromeChecker (don't destroy input) | 05.RackMonitor (`HealthIncident`), 10.* (`Coordinate`) |
| C22 | Primitive ranges and integer overflow | 02.KenzieMath | — |
| C23 | Arrays (fixed size, indexing, copying/growing) | 03.ATAStringBuilder | 01.ShoppingCart, 10.*, 18.* |
| C24 | String immutability → why `StringBuilder` exists | 03.ATAStringBuilder | 02.WordAnalyzer |
| C25 | `equals`/`hashCode` contract | 04.FlowerGarden, 03.BigSpender, 08.LinkedList | 05.Cookies, 12.KenzieGaming (cache key), 05.RackMonitor (dedupe) |
| C26 | `Comparable`/`compareTo`, natural order, consistency with `equals` | 03.UserPageVisit, 03.BigSpender | 18.* |
| C27 | `Comparator` (and `Comparator.comparing`) | 03.BigSpender | 17.Groupwork (sorts), 18.Backpacking, 18.MeetingRoom |
| C28 | `List` interface; `ArrayList` vs `LinkedList` | 03.Itinerary | 03 → CAP |
| C29 | `Map`/`HashMap` | — | 05.Portfolio, 10.Coins, 17.Drills, 18.DistinctElements |
| C30 | `Set`/`HashSet` | — | 10.*, 17.ListProcessing, 18.ThreeSum |
| C31 | Stack and Queue (`Deque`, `ArrayDeque`, `LinkedList` as `Queue`) | 09.PalindromeChecker, 09.Playlist, 09.SentenceBuilder, 09.KenzieJavaCompiler | 10.BFS |
| C32 | Generics (`List<T>`, `Node<T>`, bounded types) | — | 03 → CAP; 10.* `Node<T>` |
| C33 | Enums (with fields/methods) | 06.AmazonScout (`reverseNavigation`) | 04.FlowerGarden, 03.BigSpender, P2 |
| C34 | Interfaces | 05.Bank (`BankAccount`), 05.Cookies (`CookieInspector`) | 19.GoodReads (`ReadingLogDao`), P5 Task 4 |
| C35 | Abstract classes | 04.ShoppingAdvisor | — |
| C36 | Inheritance (`extends`, `super`, `@Override`) | 04.*, P2 (`Employee extends User`) | — |
| C37 | Polymorphism / dynamic dispatch | 04.ShoppingAdvisor, 04.VisitorLogs | 05.Cookies (list of inspectors) |
| C38 | Factory method | 04.VisitorLogs (`VisitFactory`) | — |
| C39 | Checked vs unchecked exceptions | 05.Bank, 05.Cookies | 06 → CAP |
| C40 | Custom exception classes | 05.*, 06.Fulfillment, 06.Restaurant | 07–CAP |
| C41 | try/catch/finally; propagate vs handle; wrap with cause | 05.Cookies, 05.RackMonitor, 09.Serialization | P2–CAP |
| C42 | Exception translation across layers | 05.RackMonitor (`RackMonitorDependencyException`) | 02.SubscribeAndSave (`StorageException`) |
| C43 | Input validation / guard clauses / `IllegalArgumentException` | 05.Bank (`Validator`), 06.Restaurant | 01, 02, 17.ProductInventory |
| C44 | `static` members, `static final` constants | 06.Fulfillment, 06.Restaurant, 06.ShippingBoxes | 10.MazeRunner (static methods) |
| C45 | Utility classes (private constructor) | 06.Restaurant | 10.MazeRunner |
| C46 | Builder pattern | — | 02.SubscribeAndSave (`Subscription.Builder`), P3–CAP models |
| C47 | Recursion: base case, recursive case, call stack | 08.Countdown, 08.LinkedList | 10.WordSearch (optional) |
| C48 | Lambda expressions | 12.LambdaExpressions.* | 12.IceCream, 13.IceCreamParlor, 17.* |
| C49 | Functional interfaces (`Function`, `Supplier`, `Consumer`, `Predicate`) | 12.PriceManager, 12.NumberGenerator, 12.CustomerManager, 12.ShippingHelper | 13.IceCreamParlor (Phase 4) |
| C50 | Method references | 12.NumberGenerator | 17.* |
| C51 | Collection lambda methods (`forEach`, `removeIf`, `replaceAll`) | 12.CustomerManager, 12.ShippingHelper, 12.IceCream, 13.IceCreamParlor | — |
| C52 | Streams: source → intermediate → terminal; laziness | 17.FileValidator, 17.ListProcessing, 17.Drills | 17.Groupwork |
| C53 | Collectors (`toList`, `toSet`, `groupingBy`, `counting`, `averagingInt`, `joining`) | 17.Drills (CollectingDrills) | — |
| C54 | `Optional` (`of/ofNullable/empty/map/flatMap/orElse/ifPresent`) | 17.Optionals.*, 17.Drills (OptionalDrills) | 19.Leaderboard (`getValue`) |
| C55 | Null-handling strategy (null vs empty collection vs `Optional` vs exception) | 17.ProductInventory, 17.Publisher | 02.SubscribeAndSave (DAO returns null) |
| C56 | JSON serialization with Jackson (`ObjectMapper`, annotations) | 09.Serialization | 09.IceCream (converters), P5 (`JsonStringToReferralConverter`) |
| C57 | Date/time (`ZonedDateTime`) and custom converters | — | 09.IceCream, 12.KenzieGaming, 13.*, P5 |
| C58 | Concurrency: `ExecutorService`, `Runnable`/`Callable`, futures | — | P4 (`AsynchronousService`, `CloseReservationTask`), P5 Task 3 |
| C59 | Logging (Log4j) | — | P2 (Task 2 `employeePaycheckLogsInfo`) |
| C60 | Console input (`Scanner`, `ATAUserHandler`) | — | 02.SubscribeAndSave |
| C61 | UUIDs | — | 06.ShippingBoxes |

## C. Design and architecture

| ID | Concept | T | A |
|---|---|---|---|
| C62 | Layered architecture (Controller/Activity → Service → DAO → store) | 02.SubscribeAndSave | 09.IceCream, 12, 13, 14, P2–CAP |
| C63 | DAO pattern | 05.Subscription, 09.* | 02.SubscribeAndSave, 12, 13, 19, P3–CAP |
| C64 | Activity classes (one API operation per class) | 13.EventPlanner (README) | P2, P3, 12.KenzieGaming, 19.GoodReads |
| C65 | Dependency injection / inversion of control (constructor injection) | 02.SubscribeAndSave (`App`) | 05.* (mocks need it), 12, 13, P3–CAP |
| C66 | Dagger (`@Module`, `@Provides`, `@Component`, `@Inject`) | P3 (Task 3) | 12.KenzieGaming, 13.*, 19.*, P5 |
| C67 | Spring Boot (`@RestController`, `@Service`, `@Configuration`, `@Autowired`) | 13.VideoContentService | 14, P4, LBC, P5, CAP |
| C68 | REST API design (resources, verbs, status codes, path vs query vs body) | 13.VideoContentService | 14, P4, LBC, P5, CAP |
| C69 | Request/Response models vs domain models vs records | 13.VideoContentService | 14, P4, P5, CAP |
| C70 | Model converters / mappers | P3 (`ExpenseItemConverter`) | 09.IceCream, LBC (`BookMapper`), P5, CAP |
| C71 | Single responsibility / separation of concerns | — | every design-shaped activity |
| C72 | Client classes wrapping remote services | — | 05.RackMonitor, 05.Portfolio, 05.Subscription, P5, CAP |
| C73 | Composition vs inheritance | — | 04.*, P2 |
| C74 | Interface vs abstract class | — | 04.ShoppingAdvisor, 05.Bank |
| C75 | Decorator / wrapper (caching DAO wraps non-caching DAO behind one interface) | 19.GoodReads | 12.Orders, 12.KenzieGaming, P5 Task 4 |
| C76 | Code golf vs readability | 17.Groupwork | — |

## D. Data and cloud

| ID | Concept | T | A |
|---|---|---|---|
| C77 | DynamoDB data model (table, item, attribute, partition key, sort key) | 09.*, 13.IceCreamParlor | 12, 13, 14, P3–CAP |
| C78 | `DynamoDBMapper` annotations (`@DynamoDBTable`, `@DynamoDBHashKey`, `@DynamoDBRangeKey`, `@DynamoDBTypeConverted`) | 09.*, 13.LittleLeague | 12, P3–CAP |
| C79 | `load` vs `query` vs `scan` (and cost) | 09.*, 13.EventPlanner | 13.LittleLeague |
| C80 | Pagination (`Limit`, `ExclusiveStartKey`, `LastEvaluatedKey`) | 09.Grocery, 09.IceCream | 13.EventPlanner (`GetInvitesForEvent`) |
| C81 | Filter and condition expressions | 09.ClothingStore, 13.EventPlanner (delete conditions) | — |
| C82 | Table design from access patterns | 13.IceCreamParlor, 13.EventPlanner | P3–CAP |
| C83 | Global Secondary Index (keys, projection, backfill, eventual consistency) | 13.LittleLeague, 13.EventPlanner | — |
| C84 | Spring Data DynamoDB repositories (`CrudRepository`) | — | 14, P4, LBC, P5, CAP |
| C85 | AWS Lambda handlers + API Gateway | P3, P5 | P2 (`lambda` pkg), CAP |
| C86 | Local infra via Docker (local DynamoDB, local Redis) | — | 19, P4, LBC, P5, CAP |

## E. Caching

| ID | Concept | T | A |
|---|---|---|---|
| C87 | Caching fundamentals (hit, miss, staleness, why) | 12.Orders, 12.KenzieGaming | P4, 19, P5 |
| C88 | In-memory cache (Guava `LoadingCache`, `CacheLoader`, size/expiry) | 12.Orders, 12.KenzieGaming | P4 (`CacheStore`) |
| C89 | Cache keys (composite key objects) | 12.KenzieGaming | 19.GoodReads, P5 |
| C90 | Distributed cache (Redis via Jedis), TTL | 19.Leaderboard, 19.GoodReads | P5 |
| C91 | Cache invalidation (on write, TTL, evict) | 19.GoodReads | P4 (`concertCacheUpdate_EvictFromCache`) |
| C92 | Metrics (cache hit/miss counters) | P4 | — |

## F. Algorithms and data structures

| ID | Concept | T | A |
|---|---|---|---|
| C93 | Big-O time/space complexity | — | 08.MagicIndex, 09 scan, 10.*, 13 scan vs query, 18.* |
| C94 | Problem-solving framework (understand → examples → brute force → optimize → test) | 10.BalancedParens | 10.*, 18.* |
| C95 | Linked list (nodes, references, traversal) | 08.LinkedList | 09 (queues) |
| C96 | Binary search | 08.Countdown (MagicIndex) | — |
| C97 | Stack-based matching | 09.KenzieJavaCompiler, 10.BalancedParens | — |
| C98 | Hash-based lookup to beat O(n²) | 10.Coins | 18.ThreeSum (alt) |
| C99 | Grids as graphs (nodes, neighbors, 8 directions) | 10.MazeRunner, 10.CountingIslands, 10.WordSearch | — |
| C100 | Breadth-first search (queue, visited, levels, parent map) | 10.MazeRunner, 10.CountingIslands | 10.WordSearch |
| C101 | Connected components | 10.CountingIslands | — |
| C102 | Expanding (variable-size) window | 10.KRepeatingElements, 10.MinimumWindow | — |
| C103 | Fixed-size sliding window | 18.DistinctElements, 18.MinimumSumSubset | — |
| C104 | Two pointers | 18.ContainerWithMostWater, 18.ThreeSum | — |
| C105 | Greedy algorithms (and when greedy is wrong) | 18.Backpacking, 18.MeetingRoom | — |
| C106 | Sorting as preprocessing | 18.Backpacking, 18.MeetingRoom, 18.ThreeSum | 03.UserPageVisit (sort-then-group) |

## G. Foundations track

[ADDED] Added after you confirmed the Foundations repos are in scope. Two parts: existing concepts the Foundations
repos teach (which changes their trap status), and concepts that only Foundations needs.

### Existing concepts taught (T) or assumed (A) by Foundations

| ID | Concept | T in Foundations | A in Foundations | Effect |
|---|---|---|---|---|
| C01 | Gradle | — | F13 → F29 | still never taught; now first hit at F13 |
| C02 | JUnit 5 | — (tests are provided and run, not written) | F13 → F29 | first *read* at F13; first *written* still 02 |
| C11 | UML class diagrams | F22 (read), F23 (draw) | — | **resolved** before 03 (PlantUML syntax still new at 03) |
| C19 | Classes, objects, constructors | F14, F15, F19 | F20 → F29 | **resolved** (was never taught) |
| C20 | Encapsulation | F15 (private fields + getters), F19 | — | **resolved** before 01 |
| C23 | Arrays | F05, F07, F08, F13 | — | **resolved** before 01 |
| C24 | StringBuilder | F16 (how) | F18 | **resolved** as "how"; the *why* (immutability) stays THIN |
| C28 | List / ArrayList | F17, F18, F21 | — | taught "how" before 03; `ArrayList` vs `LinkedList` still 03 |
| C32 | Generics | — | F17 (`ArrayList<String>`) | still never taught; first hit moves to F17 |
| C33 | Enums | F21 (`enum Priority`, no fields) | — | **resolved** before 03 (enums *with fields* still new) |
| C34 / C35 | Interfaces / abstract classes | F22, F23 | — | first contact moves to F22 |
| C36 / C37 | Inheritance / polymorphism (cast to subclass) | F20, F21 | — | first contact moves to F20 |
| C39–C41 | Exceptions, custom exceptions, try/catch | F25, F28 | — | first contact moves to F25 |
| C43 | Validation / guard clauses | F15 (withdraw guard), F25 (`isValid`), F28 | — | **resolved** before 01 |
| C44 | `static final` constants | F20 | F09 (`public static` helpers) | first contact moves to F20 |
| C56 | Jackson JSON | F26, F27 (serialize + deserialize) | F24 (provided code), F29 | first contact moves to F24/F26 |
| C60 | Console input (`Scanner`) | F04, F10, F18, F25, F28 | — | **resolved** (was never taught) |
| C69 | DTOs vs domain models | F24, F26, F27, F29 (DTO named, not contrasted) | — | THIN earlier; still needs the contrast |

### Concepts only Foundations needs

| ID | Concept | T | A |
|---|---|---|---|
| C107 | Running a Java program: `main`, compile/run, IDE run configuration | F01 | F02 → F12 |
| C108 | Variables, primitive types (`int`, `double`), arithmetic, precedence, int vs double division | F02, F04 | everything after |
| C109 | Conditionals and boolean logic (`if/else if/else`, `&&`, `||`, `%`, "most restrictive first") | F03, F04 | everything after |
| C110 | Loops: `while`, `for`, for-each, `do-while`, infinite loops, accumulators | F06, F07, F08 | F10 → F29 (`do-while` first in F25 unannounced) |
| C111 | Methods: parameters, return values, `public static` helpers, overloading | F09, F10, F26 (overloaded `formatURL`) | F15 (overloaded constructors) |
| C112 | `String` API: `substring`, `split`, `indexOf`, `toCharArray`, case-insensitive compare | F12, F10 | F16, F18 |
| C113 | Overriding `toString` | F21, F24 | F27 |
| C114 | HTTP basics: URL, query string, GET vs PUT, status codes, Java `HttpClient` | F26, F27, F29 | F24 (provided) |
| C115 | Reading files; CSV parsing | F28 | F25 (`fortunes.txt` provided) |
| C116 | 2-D arrays | F28 | — |
| C117 | Singleton pattern | F24 | — |
| C118 | Third-party libraries via Gradle dependencies (Apache Commons `ArrayUtils`, Jackson) | F13 | F24 → F29 |
| C119 | `Random` and simulation loops | F13, F14, F20 | F29 |

## Counts

- 106 distinct concepts.
- 25 are **never taught** by any activity (empty `T` column).
- 17 more are **assumed before they are taught** (an `A` activity comes earlier than the first `T`): C09, C11, C15,
  C20, C23, C24, C33, C42, C43, C55, C63, C64, C70, C75, C85, C91, C106.
- Together, these 42 are the prerequisite traps; see [gaps.md](gaps.md).

**After adding Foundations (F01–F29):**

- 119 distinct concepts (106 + 13 Foundations-only, C107–C119).
- **23 never taught** — C19 and C60 are now taught by Foundations.
- **11 assumed before taught** — C11, C20, C23, C24, C33, C43 are now taught before ATA needs them. Remaining:
  C09, C15, C42, C55, C63, C64, C70, C75, C85, C91, C106.
- **34 prerequisite traps** (down from 42). Foundations-only concepts C107–C119 are all taught where first used,
  except C110 `do-while` (first appears in F25 without introduction) and C111 overloading (constructors overloaded in
  F15 before overloading is named in F26).
