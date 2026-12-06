---
repo: ata-week-1
activity: ExecutingTests/ShoppingCart
concepts: [C01, C03, C04, C19, C20, C23, C43]
gap_types: [Procedural, Contextual]
status: draft
---

# 01 — Executing Tests: ShoppingCart

**Source repo:** `ata-week-1` · **Kind:** activity (test plan + hand-rolled tests) · **Prerequisites:** F29 (end of Foundations)

## Why this module exists
[ADDED] ATA starts by making you *specify* behavior before testing it: write test cases in a fixed format (name, description, GIVEN/WHEN/THEN), then turn them into code. Every later module assumes you can read a method's contract and list its edge cases.

## Read first (pre-lessons)
- [test-case-design](../../concepts/test-case-design.md) — the GIVEN/WHEN/THEN format and `methodUnderTest_testCondition_expectedBehavior` naming this activity requires

## Revisit
- [junit](../../concepts/junit.md) — the tests here are hand-rolled `main()` checks; JUnit arrives in module 02
- [input-validation](../../concepts/input-validation.md) — `addItem` rejects null/empty names and non-positive quantities
- [arrays](../../concepts/arrays.md) — `getItems()` returns an array
- [encapsulation](../../concepts/encapsulation.md) — the cart hides its map behind methods

## The activity
[ACTIVITY] Primary source: `shopping_cart_test_cases.md`, "Document your test cases in this document. Remember: Each test case should be clear and testable, specifying the relevant preconditions, invariants, and postconditions. Cover the 'happy path'… **and** less common cases… (e.g. off-by-one errors with arrays, `null`s, empty arrays, empty Strings...)".
- `ShoppingCart.addItem(String itemName, int quantity)`: quantity "must be at least one"; adding an existing item sums quantities. Item names are "*case-sensitive*".
- `ShoppingCart.updateQuantity(String itemName, int quantity)`: "must be at least zero. If the quantity is zero, the item is removed"; unknown item → `false`.
- `ShoppingCartTest`: "PARTICIPANTS: ADD YOUR addItem() tests here", "PARTICIPANTS: UPDATE updateQuantity() tests here", plus helper methods ("Feel free to use this in your tests as well!").

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew executingtests-shoppingcart-test` per the repo README. Or run `ShoppingCartTest.main` directly; it prints PASS/FAIL lines. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] The plan is the deliverable, not the code. For each method, list: happy path, boundary values (0, 1, negative), invalid inputs (null, `""`), state-dependent cases (item already present / absent), and case sensitivity. Then each bullet becomes one test method. A case almost nobody lists: `addItem` sums two `int` quantities, so adding `Integer.MAX_VALUE` to an existing item overflows (see the [integer overflow](../02-ata-week-2/01-pre-integer-overflow.md) lesson).

## Flags in the source
- README describes the ShoppingCart gradle task as "Run Unit Tests for the WordAnalyzer" (copy-paste; inventory flag 1).
- `ShoppingCartTest` Javadoc says to run "via RDE workflow", an Amazon-internal tool. Use Gradle or IntelliJ.

## After you finish
- [ExecutingTests/ShoppingCart](02-debrief-shopping-cart.md)
