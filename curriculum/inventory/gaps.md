---
repo: all
activity: all
concepts: all (C01–C106)
gap_types: [definitional, contextual, tradeoff, procedural, debugging, bridge, prerequisite]
status: draft
---

# Phase 3 — Gap analysis

[ADDED] For each concept in [concepts.md](concepts.md): how well the repos explain it, which kinds of explanation are
missing, and what the curriculum will produce to fill it.

## Legend

**Status** — what the repos themselves provide:
- **COVERED** — a checked-in file explains it well enough to learn from.
- **THIN** — named or gestured at (a Javadoc line, a `TODO`, a phase title), never explained.
- **MISSING** — nothing. The concept appears only in code you were expected to already understand.

**Gap types:** `Def` definitional · `Ctx` contextual (when/why) · `Trd` tradeoff (X vs Y) · `Proc` procedural ·
`Dbg` debugging (how it fails) · `Brg` conceptual bridge · `Pre` assumed prerequisite (used before taught).

**Deliverable:** `card` = cross-cutting concept card in `/concepts` (used in ≥2 modules; one canonical page, modules
link to it). `lesson NN` = pre-lesson inside module NN only. `note` = a short aside in a module/debrief, not worth a
standalone page.

## Headline findings

1. **Only 1 of 106 concepts is COVERED** (C03, test-case design, via `shopping_cart_test_cases.md`). 24 are THIN;
   81 are MISSING. The repos really are code without reasoning.
2. **The tradeoff column is almost entirely empty in the source.** The only tradeoff the repos ever argue is
   scan-vs-GSI and `INCLUDE` vs `ALL` projection (week 17 EventPlanner README). Every other "use X instead of Y" is
   unstated. This is the biggest single gap.
3. **Architecture vocabulary arrives in week 2 and is never defined.** `SubscribeAndSave` (Mod 02) already has
   Service → DAO → FileStorage layering, a Builder, an IoC `App` class, exception translation, and null-returning DAOs.
   Six concepts (C42, C46, C55, C62, C63, C65) are first needed here and not taught until weeks later — if ever.
4. **Infrastructure is assumed wholesale from Mod 09 on.** CloudFormation, AWS CLI, credentials, Vocareum, Docker,
   CI/CD (C15–C17, C86) are run as copy-paste commands and never explained.
5. **The DSA material names techniques but never says when to choose one.** Each puzzle Javadoc says "solvable with
   the Sliding Window Technique" — the selection decision (the actual interview skill) is never taught.
6. **Big-O (C93) is never taught** but is the implied reason for MagicIndex, scan vs query, and every puzzle.

## Prerequisite traps (used before taught, or never taught)

[ADDED] These are the places a learner hits an undefined term. Each must be explained **at or before** the first
module listed.

| First hit | Concept(s) | Where it bites |
|---|---|---|
| 01 | C19 classes/objects, C20 encapsulation, C23 arrays, C43 validation | `ShoppingCart` returns an array, rejects bad input |
| 01 | C01 Gradle, C13 Checkstyle, C14 Git/Classroom | Every repo's first command |
| 02 | C24 String immutability | `WordAnalyzer` |
| 02 | C42 exception translation, C46 Builder, C55 null strategy, C60 Scanner, C62 layering, C63 DAO, C65 DI | `SubscribeAndSave` |
| 03 | C11 UML/PlantUML, C33 enums, C106 sort-then-group | `BigSpender` diagram, `ServiceType`, `UserPageVisitGrouper` |
| 03 | C32 generics, C29 Map | `List<UserPageVisit>`, aggregation |
| 04 | C10 introspection tests, C73/C74 composition, interface vs abstract | `ShoppingAdvisor` Phase 2 |
| 05 | C72 remote-service clients | `WingnutClient`, `StockExchangeClient` |
| 06 | C61 UUID | `TrackedBox` |
| 07 (P2) | C59 logging, C64 Activity classes, C85 Lambda handlers, C12 Jacoco | Unit 2 project |
| 09 | C09 integration tests, C15 CloudFormation, C16 AWS CLI, C57 `ZonedDateTime`, C70 converters | every DynamoDB activity |
| 10 | C93 Big-O, C30 Set | every puzzle |
| 12 | C75 decorator/caching wrapper | `CachingOnlineOrdersDAO` |
| 13 | C84 Spring Data repos (not used until 14 but template is present) | — |
| 14 | C17 CI/CD, C84 Spring Data repositories, C86 Docker | week 20 `buildScripts`, `IntegrationTests` |
| 15 (P4) | C58 concurrency, C91 invalidation | `CloseReservationTask`, cache evict |
| all Group Work | C18 team roles | EventPlanner README mentions "recorder" without defining roles |

## Conceptual bridges to write

[ADDED] The connective tissue between modules. Each is a short section in the later module's pre-lesson (and linked
from the earlier card).

| Bridge | From → To | The connection |
|---|---|---|
| B01 | C65 DI → C08 Mocking | You can only swap in a mock if the dependency is *passed in*. DI (Mod 02 `App`) is why Mockito works in Mod 05. |
| B02 | C25 equals/hashCode → C89 cache keys | A cache is a `Map`; a broken `hashCode` on `GroupMembershipCacheKey` (Mod 12) means permanent misses. |
| B03 | C26 Comparable → C106 sorting-as-preprocessing → C105 greedy | Mod 03's `compareTo` is the same move Mod 18's greedy solutions start with. |
| B04 | C31 Queue → C100 BFS | Mod 09 queues are the engine of Mod 10 BFS; a stack there gives DFS. |
| B05 | C47 recursion → C95 linked list → C100 graphs | Recursive structure (a node points to the rest) generalizes to trees and graphs. |
| B06 | C49 functional interfaces → C52 streams | Every stream operation takes a Mod 12 functional interface. `filter` = `Predicate`, `map` = `Function`. |
| B07 | C55 null strategy → C54 Optional | Mod 17 Publisher literally refactors Mod 02-style null checks into `Optional`. |
| B08 | C63 DAO → C75 caching decorator | A caching DAO is just another DAO with the same interface — that's why Activities don't change (Mods 12, 19, P5). |
| B09 | C79 scan vs query → C93 Big-O | Scan is O(table); query is O(result). The GSI exists to change the complexity class. |
| B10 | C62 layering → C67/C68 Spring REST | Spring's Controller/Service/Repository is the same layering as Activity/Service/DAO, with annotations doing the wiring Dagger did. |
| B11 | C66 Dagger ↔ C67 Spring DI | Two DI containers, same idea: compile-time graph (Dagger) vs runtime classpath scanning (Spring). |
| B12 | C88 in-memory cache → C90 distributed cache | Why per-instance caches go stale across servers; what Redis buys and costs. |
| B13 | C03 test plans → C09 integration test plans | Week 1's GIVEN/WHEN/THEN is reused verbatim in week 20's `IntegrationTestPlan.md`. |

## Full classification

| ID | Concept | Status | Gap types | Deliverable | First needed |
|---|---|---|---|---|---|
| C01 | Gradle tasks & multi-project builds | MISSING | Def, Proc, Dbg, Pre | card | 01 |
| C02 | JUnit 5 basics | MISSING | Def, Proc | card | 02 |
| C03 | Test-case design (naming, GIVEN/WHEN/THEN) | **COVERED** | Ctx (why this format) | card (quotes md as [ACTIVITY]) | 01 |
| C04 | Edge cases | THIN | Ctx, Dbg | card | 01 |
| C05 | Asserting exceptions | THIN | Proc, Dbg | note in card C02 | 02 |
| C06 | Debugger use | MISSING | Proc, Dbg | lesson 02 | 02 |
| C07 | Reading unfamiliar code | MISSING | Proc, Brg | card | 02 |
| C08 | Mockito mocking | THIN | Def, Ctx, Trd (mock vs fake vs real), Proc, Dbg | card | 05 |
| C09 | Unit vs integration tests | MISSING | Def, Trd, Pre | card | 09 |
| C10 | Introspection tests | MISSING | Ctx, Dbg, Pre | note in Mod 04 | 04 |
| C11 | UML / PlantUML | THIN | Def, Proc | card | F22 |
| C12 | Code coverage / Jacoco | MISSING | Def, Ctx, Pre | note in Mod 07 | 07 |
| C13 | Checkstyle | MISSING | Ctx, Dbg, Pre | note in Mod 01 | 01 |
| C14 | Git + Classroom | MISSING | Proc, Pre | note in Mod 01 | 01 |
| C15 | CloudFormation / IaC | THIN | Def, Ctx, Trd (console vs IaC), Proc, Dbg, Pre | card | 09 |
| C16 | AWS CLI / credentials / Vocareum | MISSING | Proc, Dbg, Pre | card | 09 |
| C17 | CI/CD pipeline | MISSING | Def, Ctx, Pre | card | 14 |
| C18 | Group Work roles | MISSING | Proc | note in Mod 02 | 02 |
| C19 | Classes, objects, constructors | MISSING → THIN (F14/F15/F19 do it, never explain it) | Def, Ctx, Pre | card | F14 |
| C20 | Encapsulation | MISSING → THIN (F15 private fields) | Def, Ctx, Trd | card | F15 |
| C21 | Immutability / defensive copy | MISSING | Def, Ctx, Dbg | card | 05 |
| C22 | Integer overflow | MISSING | Def, Dbg | lesson 02 | 02 |
| C23 | Arrays | MISSING → THIN (F05/F07/F13 exercises) | Def, Trd (array vs List) | card | F05 |
| C24 | String immutability / StringBuilder | MISSING → THIN (F16 how, not why) | Def, Ctx, Trd | card (strings) + lesson 03 | F16 |
| C25 | equals/hashCode contract | MISSING | Def, Ctx, Dbg, Brg | card | 03 |
| C26 | Comparable | MISSING | Def, Ctx, Trd (vs Comparator), Dbg | card | 03 |
| C27 | Comparator | MISSING | Def, Trd | card (merged with C26) | 03 |
| C28 | List; ArrayList vs LinkedList | MISSING | Def, Trd | card | 03 |
| C29 | Map / HashMap | MISSING | Def, Ctx, Pre | card (collections) | 03 |
| C30 | Set / HashSet | MISSING | Def, Ctx, Pre | card (collections) | 10 |
| C31 | Stack & Queue | MISSING | Def, Ctx, Trd (`Stack` class vs `Deque`) | card | 09 |
| C32 | Generics | MISSING | Def, Pre | card | 03 |
| C33 | Enums | MISSING → THIN (F21) | Def, Ctx | card | F21 |
| C34 | Interfaces | MISSING | Def, Ctx, Trd | card | 05 |
| C35 | Abstract classes | MISSING | Def, Trd | card (merged with C34) | 04 |
| C36 | Inheritance | MISSING | Def, Ctx, Trd, Dbg | card | 04 |
| C37 | Polymorphism | MISSING | Def, Brg | card | 04 |
| C38 | Factory method | MISSING | Def, Ctx | note in Mod 04 | 04 |
| C39 | Checked vs unchecked | MISSING | Def, Trd | card (exceptions) | 05 |
| C40 | Custom exceptions | MISSING | Ctx, Proc | card (exceptions) | 05 |
| C41 | try/catch, propagate, wrap | MISSING | Proc, Ctx, Dbg | card (exceptions) | 05 |
| C42 | Exception translation across layers | MISSING | Ctx, Brg, Pre | card (exceptions) | 02 |
| C43 | Input validation / guard clauses | MISSING → THIN (F15, F25) | Ctx, Trd (return false vs throw) | card | F15 |
| C44 | static / constants | MISSING | Def, Ctx, Trd, Dbg | lesson 06 | 06 |
| C45 | Utility classes | MISSING | Ctx, Trd | lesson 06 | 06 |
| C46 | Builder pattern | MISSING | Def, Ctx, Trd, Pre | card | 02 |
| C47 | Recursion | THIN | Def, Ctx, Trd (vs iteration), Dbg (stack overflow) | card | 08 |
| C48 | Lambda expressions | MISSING | Def, Ctx | card (functional) | 12 |
| C49 | Functional interfaces | THIN | Def, Brg | card (functional) | 12 |
| C50 | Method references | MISSING | Def | card (functional) | 12 |
| C51 | forEach / removeIf / replaceAll | THIN | Trd (vs loops, vs streams), Dbg | card (functional) | 12 |
| C52 | Streams | THIN | Def, Ctx, Trd (vs loops), Dbg (laziness, reuse) | card | 17 |
| C53 | Collectors | THIN | Proc | card (streams) | 17 |
| C54 | Optional | MISSING | Def, Ctx, Trd, Dbg (`get()`) | card | 17 |
| C55 | Null-handling strategy | MISSING | Trd, Brg, Pre | card | 02 |
| C56 | Jackson JSON | MISSING | Def, Proc, Dbg | card | 09 |
| C57 | ZonedDateTime & converters | MISSING | Ctx, Pre | note in Mod 09 | 09 |
| C58 | Concurrency / ExecutorService | MISSING | Def, Ctx, Trd, Dbg | card | 15 |
| C59 | Logging | MISSING | Ctx, Trd (vs println), Pre | note in Mod 07 | 07 |
| C60 | Console input | MISSING → THIN (F04 onward) | Def, Dbg (`nextInt` + `nextLine`) | card | F04 |
| C61 | UUID | MISSING | Ctx, Pre | note in Mod 06 | 06 |
| C62 | Layered architecture | THIN | Def, Ctx, Trd, Brg, Pre | card | 02 |
| C63 | DAO pattern | THIN | Def, Ctx, Brg, Pre | card | 02 |
| C64 | Activity classes | THIN | Def, Ctx, Pre | card | 07 |
| C65 | Dependency injection / IoC | THIN | Def, Ctx, Trd, Brg | card | 02 |
| C66 | Dagger | MISSING | Proc, Dbg, Brg | card | 11 |
| C67 | Spring Boot | MISSING | Def, Proc, Dbg, Brg | card | 13 |
| C68 | REST API design | MISSING | Def, Ctx, Trd | card | 13 |
| C69 | Request/Response vs domain vs record models | MISSING | Ctx, Trd | card | 13 |
| C70 | Converters / mappers | MISSING | Ctx, Pre | card (merged with C69) | 09 |
| C71 | Single responsibility | MISSING | Def, Ctx | card | 02 |
| C72 | Remote-service clients | MISSING | Ctx, Pre | note in Mod 05 | 05 |
| C73 | Composition vs inheritance | MISSING | Trd | card (merged with C36) | 04 |
| C74 | Interface vs abstract class | MISSING | Trd | card (merged with C34) | 04 |
| C75 | Decorator / caching wrapper | MISSING | Def, Ctx, Brg, Pre | card | 12 |
| C76 | Code golf vs readability | THIN | Trd | note in Mod 17 debrief | 17 |
| C77 | DynamoDB data model | MISSING | Def, Ctx, Trd (vs relational) | card | 09 |
| C78 | DynamoDBMapper annotations | MISSING | Proc, Dbg | card (merged with C77) | 09 |
| C79 | load vs query vs scan | THIN (scan-vs-GSI argued in week 17 README) | Trd, Ctx, Brg | card | 09 |
| C80 | Pagination | MISSING | Def, Proc, Dbg | card | 09 |
| C81 | Filter / condition expressions | MISSING | Def, Trd (filter ≠ fewer reads) | lesson 09 | 09 |
| C82 | Table design from access patterns | MISSING | Proc, Ctx | card | 13 |
| C83 | GSI | THIN (procedural only) | Def, Trd, Dbg (backfilling, eventual consistency) | card | 13 |
| C84 | Spring Data repositories | MISSING | Def, Trd (vs DynamoDBMapper DAO), Pre | card (merged with C67) | 14 |
| C85 | AWS Lambda + API Gateway | MISSING | Def, Ctx, Trd (vs long-running server), Pre | card | 07 |
| C86 | Docker local infra | MISSING | Proc, Pre | card (merged with C16) | 14 |
| C87 | Caching fundamentals | MISSING | Def, Ctx, Trd, Dbg (staleness) | card | 12 |
| C88 | Guava LoadingCache | MISSING | Proc | card (caching) | 12 |
| C89 | Cache keys | MISSING | Proc, Dbg, Brg | card (caching) | 12 |
| C90 | Redis / TTL | MISSING | Def, Trd (vs in-memory) | card (caching) | 19 |
| C91 | Cache invalidation | MISSING | Ctx, Trd, Dbg | card (caching) | 15 |
| C92 | Metrics | MISSING | Def, Ctx | note in Mod 15 | 15 |
| C93 | Big-O | MISSING | Def, Ctx, Brg, Pre | card | 08 |
| C94 | Problem-solving framework | THIN | Proc | card | 10 |
| C95 | Linked list | MISSING | Def, Trd (vs array) | card (merged with C28) | 08 |
| C96 | Binary search | THIN | Def, Ctx, Dbg (off-by-one) | lesson 08 | 08 |
| C97 | Stack-based matching | MISSING | Proc | note in C31 card | 09 |
| C98 | Hash lookup to beat O(n²) | MISSING | Ctx, Trd | lesson 10 | 10 |
| C99 | Grids as graphs | MISSING | Def | card (BFS) | 10 |
| C100 | BFS | THIN | Def, Ctx, Trd (vs DFS), Dbg (revisits) | card | 10 |
| C101 | Connected components | MISSING | Def | card (BFS) | 10 |
| C102 | Expanding window | THIN | Def, Ctx (when), Trd | card (window techniques) | 10 |
| C103 | Fixed sliding window | THIN | Def, Ctx, Trd | card (window techniques) | 18 |
| C104 | Two pointers | THIN | Def, Ctx, Trd | card | 18 |
| C105 | Greedy | THIN | Def, Ctx, Dbg (counterexamples) | card | 18 |
| C106 | Sorting as preprocessing | MISSING | Ctx, Brg, Pre | note in C26 card | 03 |

## Foundations additions

[ADDED] Foundations-only concepts (C107–C119). The Foundations repos are better instructed than ATA (numbered
exercises with expected output), but they share the ATA pattern: *what* to type, never *why* or *when*.

| ID | Concept | Status | Gap types | Deliverable | First needed |
|---|---|---|---|---|---|
| C107 | Running a Java program | THIN | Def, Proc, Dbg | card | F01 |
| C108 | Variables, types, arithmetic | THIN | Def, Dbg (int division) | card | F02 |
| C109 | Conditionals | THIN | Ctx (ordering conditions) | card | F03 |
| C110 | Loops (incl. `do-while`) | THIN | Trd (`for` vs `while` vs for-each), Dbg (infinite, off-by-one), Pre (`do-while` in F25) | card | F06 |
| C111 | Methods, overloading | THIN | Def, Ctx (why extract a method) | card | F09 |
| C112 | String API | THIN | Def, Dbg (indices are 0-based, end-exclusive) | card (strings) | F12 |
| C113 | Overriding `toString` | MISSING | Def, Ctx | note in classes card | F21 |
| C114 | HTTP basics | MISSING | Def, Ctx, Dbg (status codes, offline APIs) | card (http-and-json) | F24 |
| C115 | Files and CSV | THIN | Proc, Dbg (paths, headers) | card | F25 |
| C116 | 2-D arrays | THIN | Def | note in arrays card | F28 |
| C117 | Singleton | THIN (comment says "there can be only one") | Def, Trd (global state, testability) | card (creational patterns) | F24 |
| C118 | Third-party libraries via Gradle | MISSING | Def, Proc, Pre | card (gradle-and-libraries) | F13 |
| C119 | `Random` / simulation | THIN | Dbg (seeding, bounds) | note in loops card | F13 |

Foundations-only bridges:

| Bridge | From → To | The connection |
|---|---|---|
| B14 | F17 `ArrayList` → 03 `ItineraryList` / `ATAStringBuilder` | Foundations used growable lists; Mod 03 makes you build the growth yourself. |
| B15 | F22/F23 UML → 03/04 PlantUML | Same diagram, now written as text so it can be versioned and tested. |
| B16 | F25/F28 exceptions → 05 HandlingExceptions | Foundations: throw and catch in one file. Mod 05: decide *which layer* catches. |
| B17 | F26/F27 DTO + Jackson → 09 Serialization, 13 API design | A DTO is the shape on the wire; the domain model is the shape in your program. |
| B18 | F24 Singleton → 02/11 DI | The Singleton is the problem DI solves: one shared instance without a global. |
| B19 | F20 casting `(Hunter)` → 04/05 polymorphism | A cast is a sign the design wants a polymorphic method. |

## What this means for Phase 5

Revised after the scope and depth answers (Foundations included, teach-from-zero):

- **Teach-from-zero** means C19, C23, C29–C32 get full cards, not refreshers.
- **~57 concept cards** after merges; final list in [00-curriculum.md](../00-curriculum.md#concept-cards).
- **8 module-local lessons** (debugger, overflow, StringBuilder internals, utility classes, binary search, filter
  expressions, hash lookup, stack-based matching).
- **100 activity debriefs**, one per inventory row (29 Foundations + 71 ATA).
- Notes are folded into the module overviews (`00-module.md`) and debriefs.

<details><summary>Original (pre-answer) estimate</summary>


- **~45 concept cards** after merges (e.g. C34+C35+C74 → `interfaces-and-abstract-classes.md`; C39–C42 →
  `exceptions.md`; C87–C91 → `caching.md`; C102+C103 → `window-techniques.md`).
- **8 module-local lessons** (debugger, overflow, StringBuilder, statics/utility classes, binary search, filter
  expressions, hash-lookup).
- **19 notes** folded into module overviews/debriefs.
- **71 activity debriefs**, one per inventory row.
- The depth answer (§11 Q3) decides whether C19, C23, C29–C32 get full cards (teach-from-zero) or one-paragraph
  refreshers pointing to Foundations (reference manual).

</details>
