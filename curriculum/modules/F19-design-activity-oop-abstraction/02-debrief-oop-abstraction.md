---
repo: design-activity-oop-abstraction
activity: Clock, ToDoList (+ToDoItem), Wallet
concepts: [C19, C20, C43]
gap_types: [Definitional, Contextual]
status: draft
---

# Debrief — Clock, ToDoList (+ToDoItem), Wallet
**Source:** design-activity-oop-abstraction / Clock, ToDoList (+ToDoItem), Wallet · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F19](00-module.md)

## What you built
Three small model classes (four with `ToDoItem`), each with a default constructor, a full constructor, getters/setters,
and validation that falls back to defaults.

## Why it was designed this way
[ADDED] "Abstraction" here means choosing which details of a real clock or wallet your class represents (hour, minute,
period, time zone) and hiding the rest. Giving you only tests trains the skill of reading tests as requirements.

## What to notice
- "Incorrect values lead to default values" is a validation *policy*. The alternative is throwing
  `IllegalArgumentException`. Which is better depends on the caller ([input-validation](../../concepts/input-validation.md)).
- Setters that validate are better than public fields. Setters for everything are still a smell
  ([encapsulation](../../concepts/encapsulation.md)).
- `ToDoList` holds `ToDoItem`s, an early has-a relationship.

## Where people get stuck
- Guessing defaults instead of reading them from the test asserts.
- Validating in the setter but not the constructor.

## Flags in the source
- None beyond the missing prose.

## Connects forward
F20 adds inheritance. ATA 02 SubscribeAndSave hands you a whole codebase to read in this test-first way
([reading-unfamiliar-code](../../concepts/reading-unfamiliar-code.md)).
