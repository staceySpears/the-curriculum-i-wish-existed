---
repo: ata-week-1 (first); ata-week-2 UnitTesting/KenzieMath; ata-week-20 IntegrationTestPlan.md
activity: 01 ShoppingCart, 02 KenzieMath, 14 IntegrationTests; every later test-writing activity
concepts: [C03, C04]
gap_types: [Contextual, Debugging, Conceptual bridge]
status: draft
---

# Test-case design: naming, GIVEN/WHEN/THEN, edge cases
**Source:** [ACTIVITY] `ata-week-1/…/shopping_cart_test_cases.md` (the most explanatory file in the repos), `ata-week-2/…/test_cases.md` · **Tags:** [ACTIVITY] + [ADDED] · **Gap type:** Contextual, Debugging, Conceptual bridge

## The problem it solves
"Write some tests" produces tests that repeat the happy path five times and miss the bug, which is always in the case
nobody thought of: an empty cart, a zero quantity, a duplicate item. A test *plan*, written before code, makes you list
the cases deliberately. A strict format makes each case unambiguous enough to turn into code.

## Definition
[ACTIVITY] The boot camp's standard, from `shopping_cart_test_cases.md`:
- **Name:** `methodUnderTest_testCondition_expectedBehavior` — "Copy the method name exactly", "Briefly name the
  condition", "Briefly explain what you'll be looking for".
- **Description:** a sentence or two.
- **GIVEN:** "A *bulleted list* of the state of the object that is relevant … Describe what you're doing to the object
  under test (rather than list method calls)".
- **WHEN:** "A *numbered list* of the actions you'll take".
- **THEN:** "A *bulleted list* of the testable results you're going to verify".
- "Cover the 'happy path' … **and** less common cases that are easy to miss … (e.g. off-by-one errors with arrays,
  `null`s, empty arrays, empty Strings...)".

[ADDED] **Edge case:** an input at or beyond the boundary of normal behavior. A checklist that covers most of them:

| Category | Try |
|---|---|
| Nothing | `null`, empty string, empty collection |
| One | single element, length-1 string |
| Boundaries | 0, 1, -1, max, max+1, first/last index |
| Duplicates | same item twice, same key different case |
| Overflow | sums near `Integer.MAX_VALUE` |
| Bad format | spaces, punctuation, wrong type |

## Mental model
[ADDED] GIVEN/WHEN/THEN is a **before-photo, an action, and an after-photo**. If you can't describe the before-photo
without listing method calls, the test is doing too much setup. If you need more than one WHEN, you are probably
testing two behaviors.

## Minimal example
[ADDED] Plan for `Inventory.remove(String sku, int qty)`:

1. **remove_quantityGreaterThanStock_returnsFalseAndKeepsStock**
   - **Description:** Removing more than is in stock is rejected without changing stock.
   - GIVEN
     - An inventory with SKU "A1" at quantity 3
   - WHEN
     1. Call `remove("A1", 5)`
   - THEN
     - returns `false`
     - quantity of "A1" is still 3

```java
@Test
void remove_quantityGreaterThanStock_returnsFalseAndKeepsStock() {
    Inventory inv = new Inventory();          // GIVEN
    inv.add("A1", 3);
    boolean result = inv.remove("A1", 5);     // WHEN
    assertFalse(result);                      // THEN
    assertEquals(3, inv.quantityOf("A1"));
}
```

## When to use it
- Before implementing a method. The plan doubles as a specification.
- When fixing a bug: write the case that reproduces it first.
- In code review, read the test names as a list of what the code promises.

## When NOT to use it / alternatives
- Exploratory spikes and throwaway prototypes don't need a written plan. Add one when the code is kept.
- When the input space is huge (parsers, math), add **property-based** or parameterized tests (`@ParameterizedTest`) on
  top of named cases.
- Integration tests need extra fields: endpoint, cleanup. [ACTIVITY] `IntegrationTestPlan.md` (Module 14) adds them.

## Common mistakes
- Names like `test1` or `addItemWorks`, which say nothing about the condition or expectation.
- THEN items that aren't checkable ("works correctly").
- Only happy paths.
- A name and an assertion that disagree. [ACTIVITY] Flag 10: the plan says `…_throwsIllegalArgumentException`, but the
  code's test is `…_throwIllegalArgumentException`.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 01 ShoppingCart**: complete the plan in `shopping_cart_test_cases.md`, then write `main()`-driven
  tests ("PARTICIPANTS: ADD YOUR addItem() tests here"). The example given is
  `updateQuantity_updateExistingItemWithZeroQuantity_removesItemFromShoppingCart`. `ShoppingCart`'s Javadoc notes that
  item names are case-sensitive, which is itself an edge case to test.
- [ACTIVITY] **ATA 02 KenzieMath**: `test_cases.md` splits "Minimum cases" from "Extension cases" (mixed signs, zeroes,
  overflow → `ArithmeticException`).
- [ACTIVITY] **ATA 14** `IntegrationTestPlan.md` reuses GIVEN/WHEN/THEN for endpoints (Bridge B13,
  [test-types](test-types.md)).

## Check yourself
1. Name the test: calling `addItem` with a quantity of 0 should be rejected.
2. Why does the standard say GIVEN should describe state "rather than list method calls"?
3. List four edge cases for `average(int[] nums)`.
4. A test has three WHEN steps and seven THEN bullets. What's likely wrong?

<details><summary>Answers</summary>

1. `addItem_withZeroQuantity_returnsFalse` (or `…_doesNotAddItem`).
2. It keeps the case readable as a specification and independent of implementation details. The *state* matters, not
   how you got there.
3. Any four of: `null` array, empty array, single element, mixed positives/negatives, zeros, values whose sum overflows
   `int`.
4. It tests several behaviors at once. Split it so each failure points to one cause.
</details>
