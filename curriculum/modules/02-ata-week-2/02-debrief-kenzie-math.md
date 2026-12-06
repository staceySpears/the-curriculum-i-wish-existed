---
repo: ata-week-2
activity: UnitTesting/KenzieMath
concepts: [C02, C04, C05, C06, C07, C22, C46, C55, C60, C62, C63, C65, C18]
gap_types: [Procedural, Debugging, Contextual, Conceptual bridge]
status: draft
---

# Debrief — UnitTesting/KenzieMath
**Source:** ata-week-2 / UnitTesting/KenzieMath · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [02](00-module.md)

## What you built
JUnit tests (and code) for `KenzieMath.add` and `average`, plus `KenzieAddition` and `TextTruncator`, from the cases in
`test_cases.md`, including exception cases.

## Why it was designed this way
[ADDED] Moving from module 01's hand-rolled `main()` checks to JUnit shows what a test framework buys you: discovery,
assertions, exception checks, and a pass/fail report the build can act on.

## What to notice
- `add_sumOutOfBounds_throwsArithmeticException` and `…Underflow…` test both directions of
  [overflow](01-pre-integer-overflow.md). The implementation sums into a wider type and compares against `Integer.MAX_VALUE`/`MIN_VALUE`.
- `add(null)` returns 0 but `average(null)` throws. Different methods, different contracts, both documented and both tested.
- `average` casts to `double` before dividing.

## Where people get stuck
- `assertThrows` with the wrong exception type, or putting the whole test body in the lambda.
- Comparing doubles with `assertEquals(expected, actual)` and no delta.

## Flags in the source
- Test name mismatch with `test_cases.md` (`throws…` vs `throw…`).
- "MAX_INTEGER/MIN_INTEGER" isn't a Java name.
- Design note: `average` overflows if the *sum* overflows, even when the average would fit.

## Connects forward
Every later module ships JUnit tests; from module 05 on, you'll add [Mockito](../../concepts/mocking.md).
