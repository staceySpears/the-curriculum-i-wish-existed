---
repo: design-activity-package-architecting
activity: Game, Main
concepts: [C35, C11]
gap_types: [Procedural, Tradeoff]
status: draft
---

# F23 — Architecting a Solution

**Source repo:** `design-activity-package-architecting` · **Kind:** activity · **Prerequisites:** F22

## Why this module exists
[ADDED] Design before code: you produce the class diagram from a written spec, then implement it.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [uml-class-diagrams](../../concepts/uml-class-diagrams.md) — draw your own: boxes, fields, methods, arrows
- [interfaces-and-abstract-classes](../../concepts/interfaces-and-abstract-classes.md) — abstract classes with abstract methods

## The activity
[ACTIVITY] Diagram `Activity-d25c….png`: a blank canvas "Create your UML class diagram here", with only `DealerService` (`+returnSet: CardSet`, `+deal(int): CardSetDTO`) and `CardSetDTO` (`+myCardSet: String`) given.
`Game.java`: "Define abstract classes here:
- The __Player__ must be implemented with … `total` for dollar amount … as double … `checkTotal()` … `updateTotal(double total)`
- A __CardHand__ … `numCards` … `cardArray` as array of `Card` values
- A __Card__ class … `value` as int value (1…13) … `suit` as String value (i.e. heart, diamond, club, spade)
- Each __Game__ … `name` … `number` of cards per hand … `betAmount` … `requestDeal(int number)` returns a `CardSetDTO` … `checkHand(CardHand hand)` returns boolean".
Tests: `canCreateGameCard`, `canCreateGameCardHand`, `canCreateGamePlayer`, `canCreatePoker`.

## How to run it
From the repo root: `./gradlew test` runs the provided tests (JUnit 5). `./gradlew run` runs `Main`. In IntelliJ, open the folder as a Gradle project and run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] Draw first (paper or PlantUML), then code. Ask: which relationships are has-a (`CardHand` has `Card`s) and which is-a (`Poker` is a `Game`)? Does `Card` need to be abstract? The spec says abstract classes, but a card has no varying behavior. Note the tension in a comment instead of silently "fixing" it.

## Flags in the source
- The spec says to define all four as abstract classes, yet `Card` and `CardHand` have no abstract behavior. A design smell worth discussing, not changing.

## After you finish
- [Game, Main](02-debrief-architecting.md)
