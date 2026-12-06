---
repo: ata-week-5
activity: GroupWork/ShoppingAdvisor, Inheritance/FlowerGarden, Inheritance/VisitorLogs
concepts: [C35, C36, C37, C38, C25, C10, C11, C18]
gap_types: [Contextual, Tradeoff, Conceptual bridge]
status: draft
---

# 04 — Inheritance and polymorphism in practice

**Source repo:** `ata-week-5` · **Kind:** activities (2) + group work · **Prerequisites:** 03

## Why this module exists
[ADDED] Inheritance stops being syntax and becomes design: adding a subclass without breaking callers, keeping `equals` correct across a hierarchy, and replacing type checks with overridden methods.

## Read first (pre-lessons)
- [test-types](../../concepts/test-types.md) — ShoppingAdvisor uses introspection tests that check class *shape*

## Revisit
- [inheritance-and-polymorphism](../../concepts/inheritance-and-polymorphism.md) — all three activities
- [interfaces-and-abstract-classes](../../concepts/interfaces-and-abstract-classes.md) — `ShoppingAdviserWidget` is abstract
- [equals-and-hashcode](../../concepts/equals-and-hashcode.md) — FlowerGarden
- [uml-class-diagrams](../../concepts/uml-class-diagrams.md) — ShoppingAdvisor Phase 1 tests your PlantUML diagram

## The activity
[ACTIVITY]
- **GroupWork/ShoppingAdvisor**: an abstract `ShoppingAdviserWidget` ("provides an Amazon customer with recommendations… contains a title and a list of ShoppingAdviserProducts") with `AmazonsChoiceAdviserWidget`; you add `EditorialAdviserWidget`. Phase 1 tests your `ShoppingAdviser.puml` (`phase1_getClassDiagram_includesExpectedTypes`), Phase 2 introspects the new class, and Phase 3 makes `ShoppingAdviserWidgetTestRenderer` accept any widget.
- **Inheritance/FlowerGarden**: `Flower` → `SymbolicFlower`; catalog search must work for both (Phases 0–2); `equals` tests on each class.
- **Inheritance/VisitorLogs**: `VisitFactory` "TODO: Return a test visit / an Amazon account visit / a Zappos account visit"; `Visit` subclasses override visualization ("default colors, internal color printing method").

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew inheritance-visitorlogs-test` per the repo README. Also `inheritance-flowergarden-test` and `groupwork-shoppingadvisor-test`. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] The common thread is **substitutability**: anywhere a parent is expected, a child must work. In ShoppingAdvisor that means the renderer takes the abstract type. In FlowerGarden, a `SymbolicFlower` must not equal a plain `Flower` with the same kind and color. In VisitorLogs, overriding replaces an `if (type == …)` chain.

## Flags in the source
- README: FlowerGarden command missing its opening backtick (flag 3).

## After you finish
- [GroupWork/ShoppingAdvisor](02-debrief-shopping-advisor.md)
- [Inheritance/FlowerGarden](02-debrief-flower-garden.md)
- [Inheritance/VisitorLogs](02-debrief-visitor-logs.md)
