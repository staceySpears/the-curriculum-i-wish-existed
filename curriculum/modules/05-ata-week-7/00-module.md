---
repo: ata-week-7
activity: HandlingExceptions/Bank, HandlingExceptions/Cookies, Mocks/Portfolio, Mocks/Subscription, GroupWork/RackMonitor
concepts: [C05, C08, C20, C21, C25, C29, C34, C39, C40, C41, C42, C43, C72, C18]
gap_types: [Definitional, Procedural, Tradeoff, Conceptual bridge]
status: draft
---

# 05 — Handling exceptions and mocking dependencies

**Source repo:** `ata-week-7` · **Kind:** activities (4) + group work · **Prerequisites:** 04

## Why this module exists
[ADDED] Two halves of writing code that depends on other code: decide what happens when a dependency fails (exceptions), and test your class without the real dependency (mocks).

## Read first (pre-lessons)
- [mocking](../../concepts/mocking.md) — `@Mock`, `@InjectMocks`, `when/thenReturn`, `verify`: Portfolio, Subscription, RackMonitor
- [maps-and-sets](../../concepts/maps-and-sets.md) — Portfolio stores stock → quantity in a Map; RackMonitor de-duplicates incidents

## Revisit
- [exceptions](../../concepts/exceptions.md) — checked vs unchecked, custom exceptions, wrapping with a cause
- [dependency-injection](../../concepts/dependency-injection.md) — mocks only work because dependencies come in through constructors
- [equals-and-hashcode](../../concepts/equals-and-hashcode.md) — Cookies tests `hashCode`; RackMonitor incidents must de-duplicate
- [encapsulation](../../concepts/encapsulation.md) — Portfolio defensive copies
- [interfaces-and-abstract-classes](../../concepts/interfaces-and-abstract-classes.md) — `BankAccount`, `CookieInspector`

## The activity
[ACTIVITY]
- **HandlingExceptions/Bank**: `Bank` "includes the functionality to transfer from one BankAccount to another"; `CheckingAccount` deposit/withdraw ("TODO: implement"); `Validator`; custom `InvalidInputException` (unchecked), `InsufficientFundsException` → `TransactionException` (checked). Test note: "you'll see that we're declaring exceptions in some of these test methods. That's because we're calling methods in these tests that throw checked exceptions".
- **HandlingExceptions/Cookies**: a Whole Foods cookie line (`Mixer`, `Oven`, `CookieInspector`s, `CookiePackager`, `ProductionLine`). "[TODO] Remove the throws lines below and implement". Hints `hint01.md`/`hint02.md` give pseudocode ("If the cookie fails inspection due to size, add to the cookies to be used for crumble").
- **Mocks/Portfolio**: `PortfolioManager` uses a `StockExchangeClient`; `Portfolio` must be "well encapsulated".
- **Mocks/Subscription**: "TODO: Something goes here" ×4 on `@Mock`/`@InjectMocks` fields and setup; "replaced with a Mock method that returns a customer 'when' the method is called"; "Add one additional 'verify' statement".
- **GroupWork/RackMonitor**: "monitors the health of racks in a data center. When called repeatedly, it will file a Wingnut maintenance request as soon as a server fails or needs inspections." `HealthIncident`: "An immutable record of a problem with a server. Allows us to 'dedupe' incidents." 

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew bank-test` per the repo README. Also `cookies-test`, `portfolio-test`, `subscription-test`, `groupwork-rackmonitor-test`. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] For each exception, decide: **handle it here** (Cookies: too small or too large → crumble), **let it propagate** (Cookies: allergens), or **translate it** into your layer's exception with the original as the cause (RackMonitor: client failures → `RackMonitorException`/`RackMonitorDependencyException`). For mocks, the question is always which collaborators to replace, and how to observe what your class did to them.

## Flags in the source
- Subscription test calls `MockitoAnnotations.initMocks(this)`, deprecated since Mockito 3.4; use `openMocks` or `MockitoExtension` (flag 28).
- RackMonitor test comment "Q&A with Luke/Behzod on 03.14.22" is a learner note (history, not instruction).

## After you finish
- [HandlingExceptions/Bank](02-debrief-bank.md)
- [HandlingExceptions/Cookies](02-debrief-cookies.md)
- [Mocks/Portfolio](02-debrief-portfolio.md)
- [Mocks/Subscription](02-debrief-subscription.md)
- [GroupWork/RackMonitor](02-debrief-rack-monitor.md)
