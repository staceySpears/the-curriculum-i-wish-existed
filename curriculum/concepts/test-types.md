---
repo: ata-week-5 (ShoppingAdvisor introspection); ata-week-16 (KenzieGaming, Orders); ata-week-20 (IntegrationTests); unit projects P2–CAP (Jacoco)
activity: 04 ShoppingAdvisor; 06 Fulfillment; 09 IceCream; 12 KenzieGaming, Orders; 13 LittleLeague, EventPlanner; 14 IntegrationTests; P2–CAP
concepts: [C09, C10, C12]
gap_types: [Definitional, Contextual, Assumed prerequisite, Conceptual bridge]
status: draft
---

# Kinds of tests: unit, integration, introspection, and coverage
**Source:** ATA 14 IntegrationTests ("Use this class to create your integration tests for the ContentModerationController") · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Assumed prerequisite, Conceptual bridge

> **Gap note (assumed-before-taught, C09):** unit vs integration tests are named in the project folder layout
> (`Application/src/test` vs `IntegrationTests/`) from P2 (module 07) on, but integration testing is only taught in
> module 14. Introspection tests (C10) and Jacoco (C12) are never explained at all.

## The problem it solves
"The tests pass" means different things depending on *which* tests. A unit test with every dependency mocked proves your
logic is right, but says nothing about whether the real DynamoDB table or the HTTP routing works. The boot camp also
uses two kinds of "test" that don't test behavior at all: **introspection tests** check that your code has the right
*shape*, and **coverage** measures how much code your tests ran. You need to know which kind is failing to know what to fix.

## Definition
| Kind | What it checks | Dependencies | Speed | Where in the boot camp |
|---|---|---|---|---|
| **Unit** | one class's logic | mocked | ms | `src/test`, `Application/src/test` |
| **Integration** | several real pieces together (controller → service → DAO → database) | real or local (Docker DynamoDB/Redis) | seconds | `IntegrationTests/` module |
| **Introspection** (reflection) | class exists, extends X, has a method with this signature, field is `private static final` | none | ms | `phase2_introspect…` tests |
| **Coverage** (Jacoco) | % of lines/branches executed by tests | n/a, it's a report | build step | `./gradlew jacocoTestReport`, build gates |

- **Test pyramid:** many unit tests, fewer integration tests, very few end-to-end tests. Lower layers are faster and
  pinpoint failures; higher layers catch wiring bugs.
- **`@ExcludeFromJacocoGeneratedReport`**: a boot camp annotation that leaves a class (e.g. a Lambda handler) out of
  the coverage percentage.

## Mental model
Building a car: **unit tests** bench-test each part, **integration tests** start the engine with the parts bolted
together, **introspection tests** check that the part is the right shape to fit the socket (not whether it works), and
**coverage** asks how many parts you actually tested.

## Minimal example
```java
// Unit: service logic, DAO mocked
@Test
void getPrice_memberDiscount_applies10Percent() {
    when(dao.load("sku1")).thenReturn(new Item("sku1", 1000));
    assertEquals(900, service.getPrice("sku1", /*member*/ true));
}

// Integration: real HTTP layer + real (local) database, no mocks
@SpringBootTest @AutoConfigureMockMvc
class ItemControllerIT {
    @Autowired MockMvc mvc;
    @Test
    void postThenGet_roundTrips() throws Exception {
        mvc.perform(post("/items").contentType("application/json").content("{\"sku\":\"s1\",\"price\":1000}"))
           .andExpect(status().isCreated());
        mvc.perform(get("/items/s1")).andExpect(jsonPath("$.price").value(1000));
    }
}

// Introspection: shape only (what the boot camp's phaseN_introspect… tests do)
@Test
void widget_extendsBaseWidget() {
    assertEquals(BaseWidget.class, EditorialWidget.class.getSuperclass());
}
```

## When to use it
- **Unit** for every branch of your logic (the bulk of your tests).
- **Integration** for wiring: serialization, database mappings, routes, configuration.
- **Introspection** only in graded or teaching settings, to force a particular design.
- **Coverage** to find untested code, not as a target in itself.

- [ADDED] **Testcontainers:** a test library that starts a Docker container (e.g. `amazon/dynamodb-local`) for the test run
  and stops it afterwards, so integration tests get a real dependency without a shared server. The team-project
  templates' `DynamoDbInitializer` uses it; Docker must be running.

## When NOT to use it / alternatives
- Don't write integration tests for logic branches. They're slow and don't tell you which piece broke.
- Don't chase 100% coverage. High coverage with weak assertions proves nothing (a test with no `assert` still "covers"
  lines).
- Introspection tests are rare in industry. They make refactoring painful.

## Common mistakes
- Running integration tests without the local database or container running, then debugging "failures" that are really
  connection errors. ATA 14 warns: "dynamodb-local is currently disabled!"
- Treating an introspection failure ("expected method `render(Widget)`") as a logic bug. It's a naming or signature
  mismatch, so read the test.
- Adding `@ExcludeFromJacocoGeneratedReport` to hit a coverage gate instead of writing tests.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 04 GroupWork/ShoppingAdvisor**: `phase2_introspectEditorialAdviserWidgetClass_hasExpectedClassHierarchy`,
  `…hasExpectedConstructor`, `phase3_introspectShoppingAdviserWidgetTestRenderer_methodHasCorrectParams`. These are the
  first introspection tests. **ATA 06 Statics/Fulfillment** checks modifiers the same way (`boxClass_inspectMethods_validateBoxDimensionsStatic`, `…Public`).
- [ACTIVITY] **ATA 12 InMemoryCaching/Orders**: "Using reflection to detect a LoadingCache field and verify that it was
  initialized."
- [ACTIVITY] **ATA 14 IntegrationTests**: write integration tests for `ContentModerationController` against
  dynamodb-local. *Bridge B13:* the test plans you wrote in [test-case-design](test-case-design.md) now apply at the
  integration level.
- [ACTIVITY] **P2–CAP** projects split `Application/src/test` (unit) from `IntegrationTests/` (integration), and Lambda
  handlers carry `@ExcludeFromJacocoGeneratedReport` (e.g. P3 `CreateExpense`).

## Check yourself
1. A unit test passes but the deployed endpoint returns 500. Which kind of test should have caught it?
2. What does an introspection test check that a unit test doesn't?
3. 95% line coverage: does that mean the code is well tested?
4. Why are unit tests the base of the pyramid?
5. Your integration tests fail with "connection refused". What do you check first?

<details><summary>Answers</summary>

1. An integration test. The bug is in wiring, configuration, or serialization, which mocks hide.
2. Structure: class names, inheritance, method signatures, modifiers, fields.
3. No. Coverage says the lines *ran*, not that the assertions were meaningful.
4. They're fast, isolated, and point to the exact failing class, so you can afford many of them.
5. Whether the local dependency (Docker DynamoDB/Redis) is running and the endpoint config points at it.
</details>
