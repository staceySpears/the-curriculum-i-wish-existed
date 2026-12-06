---
repo: ata-week-2
activity: Debugging/WordAnalyzer, UnitTesting/KenzieMath, GroupWork/SubscribeAndSave
concepts: [C02, C04, C05, C06, C07, C22, C46, C55, C60, C62, C63, C65, C18]
gap_types: [Procedural, Debugging, Contextual, Conceptual bridge]
status: draft
---

# 02 — Debugging, JUnit, and reading a layered app

**Source repo:** `ata-week-2` · **Kind:** activities (2) + group work · **Prerequisites:** 01

## Why this module exists
[ADDED] Three survival skills for working in someone else's codebase: find a bug with a debugger, pin behavior down with JUnit, and navigate an unfamiliar multi-layer application.

## Read first (pre-lessons)
- [junit](../../concepts/junit.md) — `@Test`, `assertEquals`, `assertThrows`: the KenzieMath tests
- [reading-unfamiliar-code](../../concepts/reading-unfamiliar-code.md) — how to approach SubscribeAndSave without reading every file
- [layered-architecture](../../concepts/layered-architecture.md) — Service → DAO → storage, the shape of SubscribeAndSave and every later project
- [dependency-injection](../../concepts/dependency-injection.md) — the `App` class wires objects together by hand
- [optional-and-null](../../concepts/optional-and-null.md) — SubscribeAndSave returns `null` for not-found; the policy question starts here
- [group-work](../../concepts/group-work.md) — first group activity: roles and phases

**Module-local lessons:**
- [Using a debugger](01-pre-debugger.md) — WordAnalyzer is a debugger exercise with no instructions in the repo
- [Primitive ranges and integer overflow](01-pre-integer-overflow.md) — KenzieMath must detect int overflow

## Revisit
- [test-case-design](../../concepts/test-case-design.md) — KenzieMath ships a `test_cases.md` to implement
- [exceptions](../../concepts/exceptions.md) — `ArithmeticException`, `IllegalArgumentException`, `StorageException`
- [strings](../../concepts/strings.md) — WordAnalyzer is all `charAt` and loops

## The activity
[ACTIVITY]
- **Debugging/WordAnalyzer**: "A class that finds character patterns in words. Adapted from http://www.horstmann.com/bigj/help/debugger/tutorial.html". Three methods with planted bugs; `WordAnalyzerTest.runAllTests()` prints PASS/FAIL.
- **UnitTesting/KenzieMath**: "We're keeping the tests for `add()` from the pre-work, and adding new ones for `average()`." `add` must throw `ArithmeticException` on overflow/underflow; `average` throws `IllegalArgumentException` for null/empty. Also `KenzieAddition` and `TextTruncator` tests.
- **GroupWork/SubscribeAndSave**: a Subscribe & Save service ("Subscriptions can only be made for valid amazon products by valid amazon customers") with `SubscriptionService` → `SubscriptionDAO` → `SubscriptionFileStorage`, a CLI `SubscriptionDebugUtil` ("created to help debug the SubscriptionService"), and an `App` class that "Provides inversion of control… by instantiating all of the dependencies".

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew debugging-wordanalyzer-test` per the repo README. Also `unittesting-kenziemath-addition-test`, `unittesting-kenziemath-texttruncator-test`, `unittesting-kenziemath-math-test`, `groupwork-subscribeandsave-test`, and `groupwork-subscribeandsave-cli` (runs the debug CLI). In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] WordAnalyzer is where you build the debugging habit: breakpoint before the suspect line, step, compare expected vs actual. KenzieMath is where you learn that an exception *is* a behavior to test (`assertThrows`). SubscribeAndSave is where you learn to read top-down: start at the service's public methods, follow one call to storage, ignore the rest.

## Flags in the source
- WordAnalyzer: the checked-in `countRepeatedCharacters` still starts at `i = 1`; `"aabbcdaaaadcbb"` gives 3, test expects 4 (hand-traced; inventory flag 25). The test Javadoc mentions "the Brazil package" (Amazon-internal).
- KenzieMath `test_cases.md` names `average_ofNullArray_throwsIllegalArgumentException`; the test is `…_throwIllegalArgumentException` (flag 10). Javadoc says "MAX_INTEGER/MIN_INTEGER" (flag 26).
- SubscribeAndSave `App` Javadoc mentions the "SNS MLP", an upstream project name; the same Javadoc reappears in module 13 (flag 7).

## After you finish
- [Debugging/WordAnalyzer](02-debrief-word-analyzer.md)
- [UnitTesting/KenzieMath](02-debrief-kenzie-math.md)
- [GroupWork/SubscribeAndSave](02-debrief-subscribe-and-save.md)
