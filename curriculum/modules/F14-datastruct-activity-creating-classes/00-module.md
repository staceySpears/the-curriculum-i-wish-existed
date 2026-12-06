---
repo: datastruct-activity-creating-classes
activity: Dice, Main
concepts: [C19, C119]
gap_types: [Definitional, Contextual]
status: draft
---

# F14 — Creating a Class

**Source repo:** `datastruct-activity-creating-classes` · **Kind:** activity · **Prerequisites:** F13

## Why this module exists
[ADDED] Your first class: state (dice values) and behavior (roll) bundled together, used by a separate `Main` that only coordinates.

## Read first (pre-lessons)
- [classes-and-objects](../../concepts/classes-and-objects.md) — fields, constructors, methods, objects, this

## Revisit
- [loops](../../concepts/loops.md) — 1000-iteration simulation; Random

## The activity
[ACTIVITY] `Dice.java`: "define class variables here … define class methods here" (your solution has `roll`, `getTotal`).
`Main.java`: `rollDice`, `roll1000Times`, and then "Now, [roll] the dice 1000 times again. But, re-roll both dice any time either die is a 1." "You should not need to modify the code in this method. Put your code in the two methods above."
Tests: `rollDice`, `roll1000Dice`, `roll1000DiceReRolling1s`, `runMain`.

## How to run it
From the repo root: `./gradlew test` runs the provided `MainTest` (JUnit 5). `./gradlew run` runs `com.kenzie.app.Main` (`mainClassName` in `build.gradle`). In IntelliJ, open the folder as a Gradle project and use the green ▶ next to each test. Read the test names first: they are a precise list of what's checked.

## Module notes
[ADDED] Random output can't be tested by exact value. Look at how `MainTest` checks dice anyway (ranges and totals). That's the first hint of the testability problem `Random` creates, which ATA solves later by injecting dependencies.

## Flags in the source
- "Now, the dice 1000 times again." is missing "roll" (inventory flag 18).

## After you finish
- [Dice, Main](02-debrief-dice.md)
