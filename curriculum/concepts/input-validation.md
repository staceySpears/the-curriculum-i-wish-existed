---
repo: datastruct-assessment-classes (first); realworld-activity-exceptions; realworld-assessment-working-with-files; ata-week-1
activity: F15, F19, F25, F28; ATA 01 ShoppingCart, 02 KenzieMath, 05 Bank (Validator), 06 Fulfillment/Restaurant
concepts: [C43]
gap_types: [Contextual, Tradeoff]
status: draft
---

# Input validation and guard clauses
**Source:** F15 Account, F25 `isValid`, ATA 01 ShoppingCart · **Tags:** [ADDED] · **Gap type:** Contextual, Tradeoff

## The problem it solves
Bad input that gets into an object or a calculation causes failures later and far away: a negative quantity
becomes a negative invoice three classes on. Checking input **at the boundary** makes the failure happen where the
cause is, with a clear message.

## Definition
- **Validation:** checking that input meets the rules (not null, in range, right format) before using it.
- **Guard clause:** an early `return` or `throw` at the top of a method for invalid input, so the rest of the method can
  assume valid data.
- Three ways to respond to invalid input:

| Response | Example | Use when |
|---|---|---|
| Return a sentinel / `false` | `withdraw` returns `0` | invalid input is **expected and normal** and the caller will check |
| Throw an **unchecked** exception | `IllegalArgumentException` | the *caller* broke the contract (a programming error) |
| Throw a **checked/custom** exception | `InsufficientFundsException` | a business rule failed that the caller must handle |

## Mental model
A **bouncer at the door**: check IDs once at the entrance so nobody inside has to. The further inside a bad value gets,
the harder it is to find out where it came from.

## Minimal example
```java
public Reservation reserve(String guestName, int partySize) {
    if (guestName == null || guestName.isBlank()) {
        throw new IllegalArgumentException("guestName is required");
    }
    if (partySize < 1 || partySize > 12) {
        throw new IllegalArgumentException("partySize must be 1-12, was " + partySize);
    }
    // happy path, flat and readable
    return new Reservation(guestName.trim(), partySize);
}
```

## When to use it
- At every public entry point: constructors, public methods, request handlers, parsing user input.
- Validate in the constructor so an object can never exist in an invalid state.
- Put the offending value in the message.

## When NOT to use it / alternatives
- Don't re-validate the same value in every private helper. Validate once at the boundary and trust it inside.
- Repeated rules (the same email check in five places) → one validator (ATA 05 `Validator`, ATA 06 `StringValidator`
  utility class).
- "Not found" is usually not *invalid input*. Return `Optional` or an empty collection instead
  ([optional-and-null](optional-and-null.md)).

## Common mistakes
- Silently "fixing" bad input (clamping a negative to 0) without telling anyone, which hides bugs.
- Nested `if`s for the happy path instead of guard clauses.
- Validating after side effects have happened (money moved, then the check fails).
- Error messages with no value or context ("Invalid input").

## How it shows up in this boot camp
- [ACTIVITY] **F15**: "If the account does not have enough money, then return 0 and do not modify the balance" — the
  sentinel style. `transferBetween` must print "Payment failed. Insufficient Funds." and change neither account, so
  you validate *before* moving money.
- [ACTIVITY] **F25**: "fill in this method; throw IllegalArgumentException if the number is invalid otherwise return
  true". Then a custom exception for the empty string. **F28**: throw `InvalidWeekException` "if the week entered is
  greater than 10 or less than 1".
- [ACTIVITY] **ATA 01 `shopping_cart_test_cases.md`** lists the edge cases you must reject (null, empty, zero, negative).
  **ATA 02 KenzieMath** expects `IllegalArgumentException` for null/empty arrays. **ATA 05 Bank** uses a `Validator` and
  custom checked exceptions. **ATA 06 Fulfillment** makes `validateBoxDimensions` a `public static` validator.

## Check yourself
1. `withdraw` gets an amount larger than the balance. Return `false` or throw? What does the choice depend on?
2. Why validate in the constructor rather than only in setters?
3. Rewrite as guard clauses: `if (x != null) { if (x.size() > 0) { process(x); } }`.
4. What's wrong with the message `"Invalid"`?

<details><summary>Answers</summary>

1. It depends on whether insufficient funds is a normal outcome the caller expects to check (return `false`/`0`, as F15
   does) or a rule violation the caller must deal with (a checked custom exception, as ATA 05 Bank does).
2. Otherwise an object can be created already invalid, and every method then has to defend against it.
3. `if (x == null || x.isEmpty()) return; process(x);`
4. It doesn't say which input or what value. Include both (`"week must be 1-10, was 14"`).
</details>
