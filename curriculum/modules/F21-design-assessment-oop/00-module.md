---
repo: design-assessment-oop
activity: Note, StickyNote, Priority, Main
concepts: [C33, C36, C113, C28]
gap_types: [Definitional, Contextual]
status: draft
---

# F21 — OOP (assessment): Notes and Sticky Notes

**Source repo:** `design-assessment-oop` · **Kind:** assessment · **Prerequisites:** F20

## Why this module exists
[ADDED] An assessment combining an enum, a subclass that overrides `toString`, and static list helpers that filter by state.

## Read first (pre-lessons)
- [enums](../../concepts/enums.md) — a fixed set of values as a type

## Revisit
- [inheritance-and-polymorphism](../../concepts/inheritance-and-polymorphism.md) — StickyNote extends Note
- [classes-and-objects](../../concepts/classes-and-objects.md) — overriding toString
- [lists](../../concepts/lists.md) — filtering into a new list

## The activity
[ACTIVITY] README is empty. From code and tests:
- `Priority.java`: `enum Priority { LOW, MEDIUM, HIGH }` (test `enumPriorityDefined`).
- `Note.java`: "Define public Note class here", "Override the default toString() method to return a formatted String which contains both the priority and the message", "StickyNote class" (with a status).
- `Main.java`: `noteArrayList` declaration; constants `MESSAGE_1..3` ("You can use these constant values for test messages"); static `addNote`, `peelNote`, `getActiveNotes`, `getPriorityNotes`.
- Tests include `canGetActiveNotes_NoActiveFound`, `canGetActiveNotes_EmptyList`, `canGetPriorityNotes_NoPriorityFound`, `canGetPriorityNotes_EmptyList`.

## How to run it
From the repo root: `./gradlew test` runs the provided tests (JUnit 5). `./gradlew run` runs `Main`. In IntelliJ, open the folder as a Gradle project and run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] The four *_NoFound / *_EmptyList tests are the edge cases. A filter must return an empty list, not `null`, when nothing matches. That's a null-handling policy ATA makes explicit later ([optional-and-null](../../concepts/optional-and-null.md)).

## Flags in the source
- README is empty (inventory flag 20).
- `Priority` is package-private (no `public`), which works only because everything shares a package.

## After you finish
- [Note, StickyNote, Priority, Main](02-debrief-notes.md)
