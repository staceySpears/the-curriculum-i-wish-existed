---
repo: datastruct-assessment-classes
activity: Account, Main
concepts: [C19, C20, C43, C111]
gap_types: [Contextual, Tradeoff]
status: draft
---

# F15 — Classes (assessment)

**Source repo:** `datastruct-assessment-classes` · **Kind:** assessment · **Prerequisites:** F14

## Why this module exists
[ADDED] A class with rules it must protect (no overdrafts) and an operation across two objects that must be all-or-nothing (a transfer).

## Read first (pre-lessons)
- [encapsulation](../../concepts/encapsulation.md) — private fields; the object enforces its own invariants
- [input-validation](../../concepts/input-validation.md) — sentinel return vs exception; validate before side effects

## Revisit
- [classes-and-objects](../../concepts/classes-and-objects.md) — overloaded constructors

## The activity
[ACTIVITY] `Account.java`: "create class instance variables here", "implement the following class constructors" (name; name + id; name + id + balance), getters, `makeDeposit`, and `makeWithdrawal`: "If the account has enough money, then withdraw the given amount. If the account does not have enough money, then return 0 and do not modify the balance".
`Main.transferBetween`: "attempt to withdraw the amount from the source account, and deposit it into the recipient account. You must print a message exactly like: 'Payment completed. Transferred 1000.0 from ken258192 to joe786471' … If the source account does not have enough money, then neither account should be changed … 'Payment failed. Insufficient Funds.'"
Tests: `createAccountWithName…`, `canMakeDeposit`, `canMakeSuccessfulWithdrawal`, `canMakeFailingWithdrawal`, `canMakeSuccessfulTransfer`, `canMakeFailedTransfer`, `runMain`.

## How to run it
From the repo root: `./gradlew test` runs the provided `MainTest` (JUnit 5). `./gradlew run` runs `com.kenzie.app.Main` (`mainClassName` in `build.gradle`). In IntelliJ, open the folder as a Gradle project and use the green ▶ next to each test. Read the test names first: they are a precise list of what's checked.

## Module notes
[ADDED] The transfer is a tiny version of a database transaction: check first, then change both, or change neither. Use `makeWithdrawal`'s return value to decide whether to deposit. Don't read the balance and subtract yourself, or you've bypassed the rule.

## Flags in the source
- README title: "Java Activity - Data Structures - Class Visbility" (typo, and it's an assessment; flag 20).

## After you finish
- [Account, Main](02-debrief-account.md)
