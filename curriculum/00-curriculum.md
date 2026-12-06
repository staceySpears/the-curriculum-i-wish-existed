---
repo: all (29 Foundations + 21 ATA)
activity: all
concepts: C01–C119
gap_types: n/a
status: draft
---

# The Kenzie Curriculum, Reconstructed

[ADDED] This is the spine. The boot camp's repositories are the backbone: they keep their original order, and every
activity in them is mapped 1:1. Everything here exists to supply what the repos left out: the *why*, the *when*, and
the tradeoffs. You should be able to work through it with no boot camp, no LMS, and no AI. You need a JDK, an IDE, Gradle,
and the repos.

## How to use this

1. Go module by module, in the order below. Each module folder has:
   - `00-module.md` — the activity pointers ([ACTIVITY]), what to read first, prerequisites, and module notes.
   - `01-pre-<concept>.md` — a **module-local** pre-lesson, only where the concept appears in just this module.
   - `02-debrief-<activity>.md` — one per activity. Read it **after** you finish the activity.
2. **Cross-cutting concepts live in [`concepts/`](concepts/)**, as one card each. A module links to the cards you should
   read before starting it. A card is written once and reused. When a module needs a card again, its
   `00-module.md` says what to revisit.
3. Do the activity in the original repo. The curriculum never replaces the code; it points at it.
4. Answer the card's **Check yourself** questions before reading the answers.

### Tags

| Tag | Meaning |
|---|---|
| **[ACTIVITY]** | Comes from the repos: quoted or summarized from Javadoc, `PARTICIPANTS:`/`TODO`/`PHASE n:` comments, checked-in markdown, or test names. |
| **[ADDED]** | Written to fill a gap. Nothing in the repos says it. |

### File types and templates

- **Concept cards and module-local pre-lessons** use the lesson template exactly: *The problem it solves → Definition →
  Mental model → Minimal example (fresh, not the boot camp's) → When to use it → When NOT to use it / alternatives →
  Common mistakes → How it shows up in this boot camp → Check yourself*.
- **Debriefs** use this template: *What you built → Why it was designed this way → What to notice → Where people get
  stuck → Flags in the source → Connects forward*.
- Every file starts with frontmatter: `repo`, `activity`, `concepts`, `gap_types`, `status` (`draft` / `reviewed`).

### Vocabulary (kept from the repos)

*Activity* class (one API operation per class; not an Android Activity) · *DAO* (data access object) · *Phase 0…n*
(staged steps inside one activity) · *PARTICIPANTS:* (the comment that marks your instructions) · *completion tests* ·
*Group Work* / *Group Activity* (team exercises) · *I Do / We Do / You Do* (demo → guided → solo) · *Task n* (project
milestones) · *Kata* (a small drill; Foundations) · *Targeted Session* (a live help session; appears in your notes).
Synonyms are given where each term is first defined.

### Ledger

- 100 activities (29 Foundations + 71 ATA): see [inventory/inventory.md](inventory/inventory.md).
- 119 concepts: see [inventory/concepts.md](inventory/concepts.md).
- Gaps and bridges: see [inventory/gaps.md](inventory/gaps.md).
- QA: see [qa/checklist.md](qa/checklist.md).

---

## Part I — Foundations (F01–F29)

[ADDED] The order inside Foundations is **inferred** (`intro` → `datastruct` → `design` → `realworld` → capstone). See
the inventory for the reasoning.

| Mod | Folder | Source repo | Activities | Introduces (cards) | Reinforces | Prerequisites |
|---|---|---|---|---|---|---|
| F01 | [F01-hello-world](modules/F01-hello-world/00-module.md) | hello-world | Main | running-java, git-and-workflow | — | none |
| F02 | [F02-intro-activity-variables-and-numbers](modules/F02-intro-activity-variables-and-numbers/00-module.md) | intro-activity-variables-and-numbers | Main | variables-and-types | running-java | F01 |
| F03 | [F03-intro-activity-conditionals](modules/F03-intro-activity-conditionals/00-module.md) | intro-activity-conditionals | Main | conditionals | variables-and-types | F02 |
| F04 | [F04-intro-assessment-decision-making](modules/F04-intro-assessment-decision-making/00-module.md) | intro-assessment-decision-making | LifetimeSupply, FutureAge, TemperatureConversion | console-input | variables-and-types, conditionals | F03 |
| F05 | [F05-intro-activity-arrays](modules/F05-intro-activity-arrays/00-module.md) | intro-activity-arrays | Main | arrays | variables-and-types | F02 |
| F06 | [F06-intro-activity-while-loops](modules/F06-intro-activity-while-loops/00-module.md) | intro-activity-while-loops | Main | loops | conditionals | F03 |
| F07 | [F07-intro-activity-for-loops](modules/F07-intro-activity-for-loops/00-module.md) | intro-activity-for-loops | Main | — | loops, arrays | F05, F06 |
| F08 | [F08-intro-assessment-programming-logic](modules/F08-intro-assessment-programming-logic/00-module.md) | intro-assessment-programming-logic | Main | — | loops, arrays, conditionals | F07 |
| F09 | [F09-intro-activity-methods](modules/F09-intro-activity-methods/00-module.md) | intro-activity-methods | Main | methods | strings (preview), arrays | F07 |
| F10 | [F10-intro-assessment-iterating](modules/F10-intro-assessment-iterating/00-module.md) | intro-assessment-iterating | Main | — | methods, loops, console-input, strings | F09, F12 |
| F11 | [F11-intro-activity-mad-libs](modules/F11-intro-activity-mad-libs/00-module.md) | intro-activity-mad-libs | Main (no instructions survive) | — | console-input, strings | F04 |
| F12 | [F12-intro-activity-manipulating-strings](modules/F12-intro-activity-manipulating-strings/00-module.md) | intro-activity-manipulating-strings | Main | strings | arrays, loops | F07 |
| F13 | [F13-datastruct-activity-modifying-arrays](modules/F13-datastruct-activity-modifying-arrays/00-module.md) | datastruct-activity-modifying-arrays | Main | gradle-and-libraries, junit (reading) | arrays, loops, methods | F08, F09 |
| F14 | [F14-datastruct-activity-creating-classes](modules/F14-datastruct-activity-creating-classes/00-module.md) | datastruct-activity-creating-classes | Dice, Main | classes-and-objects | loops, methods | F13 |
| F15 | [F15-datastruct-assessment-classes](modules/F15-datastruct-assessment-classes/00-module.md) | datastruct-assessment-classes | Account, Main | encapsulation, input-validation | classes-and-objects | F14 |
| F16 | [F16-datastruct-activity-dynamic-strings](modules/F16-datastruct-activity-dynamic-strings/00-module.md) | datastruct-activity-dynamic-strings | Main | — (strings §StringBuilder) | strings, loops | F12, F13 |
| F17 | [F17-datastruct-activity-dynamic-arrays](modules/F17-datastruct-activity-dynamic-arrays/00-module.md) | datastruct-activity-dynamic-arrays | Main | lists, generics | arrays | F13 |
| F18 | [F18-datastruct-assessment-dynamic-lists](modules/F18-datastruct-assessment-dynamic-lists/00-module.md) | datastruct-assessment-dynamic-lists | Main | — | lists, strings, console-input, loops | F16, F17 |
| F19 | [F19-design-activity-oop-abstraction](modules/F19-design-activity-oop-abstraction/00-module.md) | design-activity-oop-abstraction | Clock, ToDoList (+ToDoItem), Wallet | — | classes-and-objects, encapsulation, input-validation | F15 |
| F20 | [F20-design-activity-oop-statics-constants](modules/F20-design-activity-oop-statics-constants/00-module.md) | design-activity-oop-statics-constants | Traveler, Hunter, Doctor, Wagon, Main | inheritance-and-polymorphism, static-and-constants | classes-and-objects, lists | F19 |
| F21 | [F21-design-assessment-oop](modules/F21-design-assessment-oop/00-module.md) | design-assessment-oop | Note, StickyNote, Priority, Main | enums | inheritance-and-polymorphism, lists, classes-and-objects (toString) | F20 |
| F22 | [F22-design-activity-package-interfaces](modules/F22-design-activity-package-interfaces/00-module.md) | design-activity-package-interfaces | OrderSystem, Main | interfaces-and-abstract-classes, uml-class-diagrams | inheritance-and-polymorphism | F21 |
| F23 | [F23-design-activity-package-architecting](modules/F23-design-activity-package-architecting/00-module.md) | design-activity-package-architecting | Game, Main | — | interfaces-and-abstract-classes, uml-class-diagrams | F22 |
| F24 | [F24-design-assessment-package](modules/F24-design-assessment-package/00-module.md) | design-assessment-package | Logger, BookRequest, LibraryBook, Main | creational-patterns, http-and-json (preview) | classes-and-objects, lists | F23 |
| F25 | [F25-realworld-activity-exceptions](modules/F25-realworld-activity-exceptions/00-module.md) | realworld-activity-exceptions | Main | exceptions, files-and-csv (reading a file) | console-input, loops (`do-while`), input-validation | F18, F24 |
| F26 | [F26-realworld-activity-input-http](modules/F26-realworld-activity-input-http/00-module.md) | realworld-activity-input-http | ActivityDTO, Main | http-and-json, dtos-and-models | methods (overloading), strings | F25 |
| F27 | [F27-realworld-assessment-input-output](modules/F27-realworld-assessment-input-output/00-module.md) | realworld-assessment-input-output | FruitDTO, FruitHttpClient, Main | — | http-and-json, dtos-and-models, lists | F26 |
| F28 | [F28-realworld-assessment-working-with-files](modules/F28-realworld-assessment-working-with-files/00-module.md) | realworld-assessment-working-with-files | Main | — (files-and-csv full, arrays §2-D) | exceptions, console-input | F25 |
| F29 | [F29-foundations-capstone](modules/F29-foundations-capstone/00-module.md) | foundations-capstone | Main, CustomHttpClient, Clues/CluesDTO/Category/Game | — | everything in Part I | F28, F27 |

## Part II — Amazon Technical Academy track (01–21)

[ADDED] The module number is the repo's position, not its week number (weeks 3, 6, 9–11, 13, 15, 18–19, 21–24 and 26–27
have no repo).

| Mod | Folder | Source repo | Activities | Introduces (cards / local lessons) | Reinforces | Prerequisites |
|---|---|---|---|---|---|---|
| 01 | [01-ata-week-1](modules/01-ata-week-1/00-module.md) | ata-week-1 | ExecutingTests/ShoppingCart | test-case-design | arrays, input-validation, gradle-and-libraries | Part I |
| 02 | [02-ata-week-2](modules/02-ata-week-2/00-module.md) | ata-week-2 | Debugging/WordAnalyzer, UnitTesting/KenzieMath, GroupWork/SubscribeAndSave | junit (writing), reading-unfamiliar-code, layered-architecture, dependency-injection (idea), optional-and-null (§null strategy), group-work; *local:* debugger, integer-overflow | test-case-design, exceptions, strings | 01 |
| 03 | [03-ata-week-4](modules/03-ata-week-4/00-module.md) | ata-week-4 | Comparable/UserPageVisit, GroupActivity/BigSpender, Lists/ItineraryList, StringBuilder/ATAStringBuilder | comparable-and-comparator, equals-and-hashcode, maps-and-sets; *local:* dynamic-array-internals | lists, generics, uml-class-diagrams (PlantUML), enums | 02 |
| 04 | [04-ata-week-5](modules/04-ata-week-5/00-module.md) | ata-week-5 | GroupWork/ShoppingAdvisor, Inheritance/FlowerGarden, Inheritance/VisitorLogs | test-types (§introspection) | inheritance-and-polymorphism, interfaces-and-abstract-classes, equals-and-hashcode, creational-patterns (factory) | 03 |
| 05 | [05-ata-week-7](modules/05-ata-week-7/00-module.md) | ata-week-7 | HandlingExceptions/Bank, HandlingExceptions/Cookies, Mocks/Portfolio, Mocks/Subscription, GroupWork/RackMonitor | mocking | exceptions (§translation), dependency-injection, encapsulation (§defensive copies), interfaces-and-abstract-classes | 04 |
| 06 | [06-ata-week-8](modules/06-ata-week-8/00-module.md) | ata-week-8 | Statics/Fulfillment, Statics/Restaurant, Statics/ShippingBoxes, GroupActivity/AmazonScout | dates-and-ids (§UUID); *local:* utility-classes | static-and-constants, exceptions, enums, test-types | 05 |
| 07 | [07-ata-unit-two-project](modules/07-ata-unit-two-project/00-module.md) | ata-unit-two-project | (project, Tasks 1–7) | logging, aws-lambda (§handler shape) | layered-architecture, exceptions, inheritance-and-polymorphism, mocking | 06 |
| 08 | [08-ata-week-12](modules/08-ata-week-12/00-module.md) | ata-week-12 | Recursion/Countdown (incl. MagicIndex), Recursion/LinkedList | recursion, big-o; *local:* binary-search | lists (§linked list), equals-and-hashcode, generics | 07 |
| 09 | [09-ata-week-14](modules/09-ata-week-14/00-module.md) | ata-week-14 | DynamoDBScan/ClothingStore, DynamoDBScan/Grocery, DynamoDBScan/IceCream, Serialization/Order, StacksAndQueues/PalindromeChecker, StacksAndQueues/Playlist, StacksAndQueues/SentenceBuilder, GroupWork/KenzieJavaCompiler | dynamodb, infrastructure, stacks-and-queues; *local:* filter-expressions, stack-based-matching | http-and-json (§Jackson), exceptions, dates-and-ids (§ZonedDateTime), dtos-and-models (§converters) | 08 |
| 10 | [10-ata-code-puzzles-set-one](modules/10-ata-code-puzzles-set-one/00-module.md) | ata-code-puzzles-set-one | GettingStarted/BalancedParens, GettingStarted/Coins, BreadthFirstSearch/MazeRunner, BreadthFirstSearch/CountingIslands, BreadthFirstSearch/WordSearch, ExpandingWindow/KRepeatingElements, ExpandingWindow/MinimumWindow | problem-solving, grids-and-bfs, window-techniques; *local:* hash-lookup | big-o, stacks-and-queues, maps-and-sets | 09 |
| 11 | [11-ata-unit-three-project](modules/11-ata-unit-three-project/00-module.md) | ata-unit-three-project | (project) | dependency-injection (§Dagger) | aws-lambda, dynamodb, dtos-and-models, test-types (§integration) | 10 |
| 12 | [12-ata-week-16](modules/12-ata-week-16/00-module.md) | ata-week-16 | InMemoryCaching/Orders, InMemoryCaching/KenzieGaming, LambdaExpressions/PriceManager, LambdaExpressions/NumberGenerator, LambdaExpressions/CustomerManager, LambdaExpressions/ShippingHelper, GroupActivity/IceCream | caching, functional-interfaces-and-lambdas | equals-and-hashcode (§cache keys), layered-architecture (§decorator), test-types | 11 |
| 13 | [13-ata-week-17](modules/13-ata-week-17/00-module.md) | ata-week-17 | APIDesign/VideoContentService, DynamoDBIndexDesign/LittleLeague, DynamoDBTableDesign/IceCreamParlor, GroupWork/KenzieEventPlanner | rest-api-design, dynamodb-design-and-gsi, spring-boot (intro) | dynamodb, infrastructure, functional-interfaces-and-lambdas, dtos-and-models | 12 |
| 14 | [14-ata-week-20](modules/14-ata-week-20/00-module.md) | ata-week-20 | (repo: Application, UserSystem, IntegrationTests, IntegrationTestPlan.md) | — (test-types §integration full) | spring-boot, test-case-design, infrastructure (§Docker, CI) | 13 |
| 15 | [15-ata-unit-four-project](modules/15-ata-unit-four-project/00-module.md) | ata-unit-four-project | (project) | concurrency | spring-boot, caching, dynamodb, rest-api-design | 14 |
| 16 | [16-ata-lbc-project](modules/16-ata-lbc-project/00-module.md) | ata-lbc-project (team) | (project) | — | spring-boot, rest-api-design, dynamodb, group-work, git-and-workflow | 15 |
| 17 | [17-ata-week-25](modules/17-ata-week-25/00-module.md) | ata-week-25 | Streams/FileValidator, Streams/ListProcessing, Streams/Drills, Optionals/ProductInventory, Optionals/Publisher, Groupwork (ProductPage) | streams, optional-and-null (§Optional) | functional-interfaces-and-lambdas, maps-and-sets, comparable-and-comparator | 16 |
| 18 | [18-ata-code-puzzles-set-two](modules/18-ata-code-puzzles-set-two/00-module.md) | ata-code-puzzles-set-two | Greedy/Backpacking, Greedy/MeetingRoom, SlidingWindow/DistinctElements, SlidingWindow/MinimumSumSubset, TwoPointer/ContainerWithMostWater, TwoPointer/ThreeSum | greedy, two-pointers | window-techniques, comparable-and-comparator (§sorting as preprocessing), problem-solving, big-o | 17 |
| 19 | [19-ata-week-28](modules/19-ata-week-28/00-module.md) | ata-week-28 | AdvancedCaching/Leaderboard, AdvancedCaching/GoodReads | — (caching §distributed, §invalidation) | optional-and-null, infrastructure (§local Redis), mocking | 18 |
| 20 | [20-ata-unit-five-project](modules/20-ata-unit-five-project/00-module.md) | ata-unit-five-project | (project, Tasks 1–4) | — | caching, concurrency, aws-lambda, interfaces-and-abstract-classes | 19 |
| 21 | [21-ata-capstone-project](modules/21-ata-capstone-project/00-module.md) | ata-capstone-project (team) | (project) | — | everything; infrastructure (§CI/CD) | 20 |

---

## Concept cards

[ADDED] 57 cards. "First" is the module that links the card as a pre-lesson; later modules link it again under
*Revisit*.

| Card | Concept IDs | First |
|---|---|---|
| [running-java](concepts/running-java.md) | C107 | F01 |
| [git-and-workflow](concepts/git-and-workflow.md) | C14, C13 | F01 |
| [variables-and-types](concepts/variables-and-types.md) | C108 | F02 |
| [conditionals](concepts/conditionals.md) | C109 | F03 |
| [console-input](concepts/console-input.md) | C60 | F04 |
| [arrays](concepts/arrays.md) | C23, C116 | F05 |
| [loops](concepts/loops.md) | C110, C119 | F06 |
| [methods](concepts/methods.md) | C111 | F09 |
| [strings](concepts/strings.md) | C112, C24 | F12 |
| [gradle-and-libraries](concepts/gradle-and-libraries.md) | C01, C118 | F13 |
| [junit](concepts/junit.md) | C02, C05 | F13 |
| [classes-and-objects](concepts/classes-and-objects.md) | C19, C113 | F14 |
| [encapsulation](concepts/encapsulation.md) | C20, C21 | F15 |
| [input-validation](concepts/input-validation.md) | C43 | F15 |
| [lists](concepts/lists.md) | C28, C95 | F17 |
| [generics](concepts/generics.md) | C32 | F17 |
| [inheritance-and-polymorphism](concepts/inheritance-and-polymorphism.md) | C36, C37, C73 | F20 |
| [static-and-constants](concepts/static-and-constants.md) | C44 | F20 |
| [enums](concepts/enums.md) | C33 | F21 |
| [interfaces-and-abstract-classes](concepts/interfaces-and-abstract-classes.md) | C34, C35, C74 | F22 |
| [uml-class-diagrams](concepts/uml-class-diagrams.md) | C11 | F22 |
| [creational-patterns](concepts/creational-patterns.md) | C117, C46, C38 | F24 |
| [exceptions](concepts/exceptions.md) | C39, C40, C41, C42 | F25 |
| [files-and-csv](concepts/files-and-csv.md) | C115 | F25 |
| [http-and-json](concepts/http-and-json.md) | C114, C56 | F26 |
| [dtos-and-models](concepts/dtos-and-models.md) | C69, C70 | F26 |
| [test-case-design](concepts/test-case-design.md) | C03, C04 | 01 |
| [reading-unfamiliar-code](concepts/reading-unfamiliar-code.md) | C07 | 02 |
| [layered-architecture](concepts/layered-architecture.md) | C62, C63, C64, C71, C72 | 02 |
| [dependency-injection](concepts/dependency-injection.md) | C65, C66 | 02 |
| [optional-and-null](concepts/optional-and-null.md) | C55, C54 | 02 |
| [group-work](concepts/group-work.md) | C18 | 02 |
| [comparable-and-comparator](concepts/comparable-and-comparator.md) | C26, C27, C106 | 03 |
| [equals-and-hashcode](concepts/equals-and-hashcode.md) | C25 | 03 |
| [maps-and-sets](concepts/maps-and-sets.md) | C29, C30 | 03 |
| [test-types](concepts/test-types.md) | C09, C10, C12 | 04 |
| [mocking](concepts/mocking.md) | C08 | 05 |
| [dates-and-ids](concepts/dates-and-ids.md) | C57, C61 | 06 |
| [logging](concepts/logging.md) | C59 | 07 |
| [aws-lambda](concepts/aws-lambda.md) | C85 | 07 |
| [recursion](concepts/recursion.md) | C47 | 08 |
| [big-o](concepts/big-o.md) | C93 | 08 |
| [dynamodb](concepts/dynamodb.md) | C77, C78, C79, C80 | 09 |
| [infrastructure](concepts/infrastructure.md) | C15, C16, C17, C86 | 09 |
| [stacks-and-queues](concepts/stacks-and-queues.md) | C31 | 09 |
| [problem-solving](concepts/problem-solving.md) | C94 | 10 |
| [grids-and-bfs](concepts/grids-and-bfs.md) | C99, C100, C101 | 10 |
| [window-techniques](concepts/window-techniques.md) | C102, C103 | 10 |
| [caching](concepts/caching.md) | C87, C88, C89, C90, C91, C92, C75 | 12 |
| [functional-interfaces-and-lambdas](concepts/functional-interfaces-and-lambdas.md) | C48, C49, C50, C51 | 12 |
| [rest-api-design](concepts/rest-api-design.md) | C68 | 13 |
| [dynamodb-design-and-gsi](concepts/dynamodb-design-and-gsi.md) | C82, C83 | 13 |
| [spring-boot](concepts/spring-boot.md) | C67, C84 | 13 |
| [concurrency](concepts/concurrency.md) | C58 | 15 |
| [streams](concepts/streams.md) | C52, C53, C76 | 17 |
| [two-pointers](concepts/two-pointers.md) | C104 | 18 |
| [greedy](concepts/greedy.md) | C105 | 18 |

### Module-local pre-lessons

| Lesson | Concept | Module |
|---|---|---|
| [debugger](modules/02-ata-week-2/01-pre-debugger.md) | C06 | 02 |
| [integer-overflow](modules/02-ata-week-2/01-pre-integer-overflow.md) | C22 | 02 |
| [dynamic-array-internals](modules/03-ata-week-4/01-pre-dynamic-array-internals.md) | C24 (internals), C23 | 03 |
| [utility-classes](modules/06-ata-week-8/01-pre-utility-classes.md) | C45 | 06 |
| [binary-search](modules/08-ata-week-12/01-pre-binary-search.md) | C96 | 08 |
| [filter-expressions](modules/09-ata-week-14/01-pre-filter-expressions.md) | C81 | 09 |
| [stack-based-matching](modules/09-ata-week-14/01-pre-stack-based-matching.md) | C97 | 09 |
| [hash-lookup](modules/10-ata-code-puzzles-set-one/01-pre-hash-lookup.md) | C98 | 10 |

### Bridges (where they're written)

| Bridge | Written in | Linked from |
|---|---|---|
| B01 DI → mocking | mocking | dependency-injection |
| B02 equals/hashCode → cache keys | caching | equals-and-hashcode |
| B03 Comparable → sorting → greedy | greedy | comparable-and-comparator |
| B04 Queue → BFS | grids-and-bfs | stacks-and-queues |
| B05 recursion → linked list → graphs | recursion | lists, grids-and-bfs |
| B06 functional interfaces → streams | streams | functional-interfaces-and-lambdas |
| B07 null strategy → Optional | optional-and-null | — |
| B08 DAO → caching decorator | caching | layered-architecture |
| B09 scan vs query → Big-O | dynamodb-design-and-gsi | big-o, dynamodb |
| B10 layering → Spring REST | spring-boot | layered-architecture |
| B11 Dagger ↔ Spring DI | spring-boot | dependency-injection |
| B12 in-memory → distributed cache | caching | — |
| B13 test plans → integration test plans | test-types | test-case-design |
| B14 ArrayList → build-your-own growth | 03 local: dynamic-array-internals | lists |
| B15 UML → PlantUML | uml-class-diagrams | — |
| B16 Foundations exceptions → layered exceptions | exceptions | — |
| B17 DTO + Jackson → serialization, API models | dtos-and-models | http-and-json |
| B18 Singleton → DI | dependency-injection | creational-patterns |
| B19 casting → polymorphism | inheritance-and-polymorphism | — |
