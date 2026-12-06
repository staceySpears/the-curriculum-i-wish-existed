---
repo: datastruct-* (first contact: tests provided); ata-week-2 UnitTesting/KenzieMath (first written)
activity: F13–F29 (run), 02 KenzieMath (write), 05 Bank (assertThrows), every later activity
concepts: [C02, C05]
gap_types: [Definitional, Procedural, Debugging]
status: draft
---

# JUnit 5: writing and reading unit tests
**Source:** F13 `MainTest.java` (provided), 02 UnitTesting/KenzieMath (written) · **Tags:** [ADDED] · **Gap type:** Definitional, Procedural, Debugging

## The problem it solves
Running `main` and checking the console by eye works once. It doesn't work after every change, for every edge case,
for every method. An automated test states one expectation in code and checks it in milliseconds, every time you run
the suite.

## Definition
- A **unit test** is a method annotated `@Test` that calls a small piece of code and **asserts** something about the
  result.
- **Assertions** (`org.junit.jupiter.api.Assertions`): `assertEquals(expected, actual)`, `assertTrue(cond)`,
  `assertFalse`, `assertNull`, `assertNotNull`, `assertArrayEquals`, and
  `assertThrows(ExceptionType.class, () -> code)`.
- **Lifecycle:** `@BeforeEach` runs before every test (fresh setup). `@AfterEach` runs after.
  `@BeforeAll`/`@AfterAll` run once per class (must be `static`).
- A test **passes** if it finishes without a failed assertion or an unexpected exception.

## Mental model
Every test is **Arrange → Act → Assert** (same as the boot camp's GIVEN/WHEN/THEN, see
[test-case-design](test-case-design.md)). One test should fail for one reason. Then a red test name tells you what
broke without reading its body.

## Minimal example
```java
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

class TemperatureTest {
    private Temperature t;

    @BeforeEach
    void setUp() { t = new Temperature(); }

    @Test
    void toFahrenheit_zeroCelsius_returns32() {
        double result = t.toFahrenheit(0);           // Act
        assertEquals(32.0, result, 0.0001);          // doubles need a tolerance
    }

    @Test
    void toFahrenheit_belowAbsoluteZero_throws() {
        assertThrows(IllegalArgumentException.class, () -> t.toFahrenheit(-300));
    }
}
```

## When to use it
- For every method with logic, the happy path plus each edge case you can name.
- Before fixing a bug: write a failing test that reproduces it, then fix. The test stops the bug coming back.

## When NOT to use it / alternatives
- To check how *several* real components work together (Spring + DynamoDB), use integration tests
  ([test-types](test-types.md), ATA Module 14).
- When a dependency is slow or remote, don't call it from a unit test. Replace it with a mock
  ([mocking](mocking.md), ATA Module 05).
- Tests of trivial getters/setters add little.

## Common mistakes
- Swapping `expected` and `actual`. The failure message then reads backwards.
- `assertEquals` on doubles without a delta.
- Tests that depend on each other's order or on shared mutable state. Use `@BeforeEach`.
- Asserting on `System.out` text when the method could return a value.
- A test that never fails, because it asserts nothing or catches the exception itself.

## How it shows up in this boot camp
- [ACTIVITY] **F13–F29** ship `MainTest.java` files you *run*, not write. They capture `System.out` ("Set up streams to
  test console input and output") and feed `System.in`. That's why the exercises insist on exact output strings.
  Several end with `runMain` — "Does the program run? This should pass automatically".
- [ACTIVITY] **F25**'s test file says "DO NOT attempt to run these tests until you have resolved the compiler issues!" A
  test class that doesn't compile stops the whole suite.
- [ACTIVITY] **ATA 01 ShoppingCart** writes `main()`-driven checks by hand first. **ATA 02 KenzieMath** converts them to
  JUnit from `test_cases.md`, including exception cases. **ATA 05 Bank** uses `assertThrows` with custom exceptions.
- [ACTIVITY] ATA calls the tests that check your finished work **completion tests**.

## Check yourself
1. What three parts should every test body have?
2. Write an assertion that `divide(1, 0)` throws `ArithmeticException`.
3. Why put setup in `@BeforeEach` instead of a field initializer shared by every test?
4. A test named `average_emptyArray_throwsIllegalArgumentException` fails. What do you already know?

<details><summary>Answers</summary>

1. Arrange (set up inputs), Act (call the method), Assert (check the result).
2. `assertThrows(ArithmeticException.class, () -> divide(1, 0));`
3. Each test gets a fresh object, so one test's changes can't leak into another and order doesn't matter. (JUnit 5 also
   creates a new instance per test, but `@BeforeEach` makes the setup explicit and the right place for logic.)
4. Which method (`average`), which input (empty array), and what was expected (an `IllegalArgumentException`) but
   didn't happen. That's why the boot camp's naming convention matters.
</details>
