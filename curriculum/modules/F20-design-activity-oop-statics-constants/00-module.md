---
repo: design-activity-oop-statics-constants
activity: Traveler, Hunter, Doctor, Wagon, Main
concepts: [C36, C37, C44, C28]
gap_types: [Definitional, Contextual, Conceptual bridge]
status: draft
---

# F20 — Inheritance, Statics and Constants (wagon-trail simulation)

**Source repo:** `design-activity-oop-statics-constants` · **Kind:** activity · **Prerequisites:** F19

## Why this module exists
[ADDED] A simulation with several kinds of traveler and named constants for every game rule. It's the first inheritance hierarchy, and the cast it requires shows why polymorphism matters.

## Read first (pre-lessons)
- [inheritance-and-polymorphism](../../concepts/inheritance-and-polymorphism.md) — extends, super, override, casting; is-a vs has-a
- [static-and-constants](../../concepts/static-and-constants.md) — static final constants; shared vs per-object state

## Revisit
- [lists](../../concepts/lists.md) — Wagon holds a list of Travelers
- [loops](../../concepts/loops.md) — day-by-day simulation loop

## The activity
[ACTIVITY] README: "Object Oriented Programming Inheritance and Statics and Constants". In `Main.java`: "This activity has a part one and part two. We have placed TODO statements where you need to uncomment for part two. Find them using View -> Tool Windows -> TODO tab". "Declare Constants Here" (solution: `TOTAL_MILES`, `MILES_PER_DAY`, `FOOD_EXCHANGE`, `MAX_DAYS`, `WAGON_SIZE`, `HUNT_DAYS`).
Simulation comments: "For-each member in wagon: eat and update healthy status", "Cast to Hunter in order to call specific version of hunt", "Check if hunting day - use modulo math to see if HUNT_DAYS divides evenly into totalDays", "If quarantine, hunters give food to someone out of food", "If quarantined, doctors attempt to heal one person", "Check after MAX_DAYS loop if the wagon made it".
Tests: `TravelerTest`, `HunterTest` (`canGiveFood`), `DoctorTest` (`canHeal`), `WagonTest` (`canTravelerJoin`, `checkShouldQuarantine`, `canLoadWagon`).

## How to run it
From the repo root: `./gradlew test` runs the provided `MainTest` (JUnit 5). `./gradlew run` runs `com.kenzie.library.Main` (`mainClassName` in `build.gradle`). In IntelliJ, open the folder as a Gradle project and use the green ▶ next to each test. Read the test names first: they are a precise list of what's checked.

## Module notes
[ADDED] Count the casts in `Main`. Each `(Hunter) t` / `(Doctor) t` plus an `instanceof` check is a decision the objects could make themselves. Try it: give `Traveler` a no-op `takeTurn(Wagon w)`, override it in `Hunter` (give food) and `Doctor` (heal), and the loop becomes `for (Traveler t : wagon) t.takeTurn(wagon);`. That's Bridge B19.

## Flags in the source
- `NUM_TRAVELERS`, `NUM_HUNTERS`, `NUM_DOCTORS` are named like constants but declared `public static int` (not `final`). Either make them `final` or rename them.
- Methods `OregonTrailPartOne`/`OregonTrailPartTwo` use PascalCase; Java convention is camelCase.
- The activity is themed on a well-known 1970s educational game; only the theme is borrowed.

## After you finish
- [Traveler, Hunter, Doctor, Wagon, Main](02-debrief-wagon-trail.md)
