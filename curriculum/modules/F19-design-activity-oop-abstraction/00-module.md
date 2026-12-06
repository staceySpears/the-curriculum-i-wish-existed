---
repo: design-activity-oop-abstraction
activity: Clock, ToDoList (+ToDoItem), Wallet
concepts: [C19, C20, C43]
gap_types: [Definitional, Contextual]
status: draft
---

# F19 — OOP and Abstraction

**Source repo:** `design-activity-oop-abstraction` · **Kind:** activity · **Prerequisites:** F15

## Why this module exists
[ADDED] Modeling from tests alone: you get no description, only test names and asserts. Real codebases often hand you exactly that.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [classes-and-objects](../../concepts/classes-and-objects.md) — default vs full constructors
- [encapsulation](../../concepts/encapsulation.md) — invalid values fall back to defaults
- [junit](../../concepts/junit.md) — reading tests as a spec

## The activity
[ACTIVITY] README: "Java Activity - Design Patterns - Object Oriented Programming and Abstraction … Follow the instructions on lms.kenzie.academy". The tests are the spec:
- `ClockTest`: `canCreateDefaultClock`, `canCreateClock`, `canSetHour`, `canSetMinute`, `canSetPeriod`, `canSetTimeZone` — "clock2 - correct values entered", "clock3 - incorrect values leads to default values".
- `ToDoItemTest`: default and full (description, priority), `setIsDone`. `ToDoListTest`: listName, maxItems, `canSetItemList`.
- `WalletTest`: owner, numCreditCards, totalCash.

## How to run it
From the repo root: `./gradlew test` runs the provided `MainTest` (JUnit 5). In IntelliJ, open the folder as a Gradle project and use the green ▶ next to each test. Read the test names first: they are a precise list of what's checked.

## Module notes
[ADDED] Read each test's arrange section to learn the constructor signatures, and its asserts to learn the defaults and validation rules. Write down the class shape (fields, constructors, rules) before coding. That's a UML class box without the drawing (F22).

## Flags in the source
- Tests-only activity: the class shape is inferred, not stated.

## After you finish
- [Clock, ToDoList (+ToDoItem), Wallet](02-debrief-oop-abstraction.md)
