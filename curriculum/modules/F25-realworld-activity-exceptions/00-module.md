---
repo: realworld-activity-exceptions
activity: Main
concepts: [C39, C40, C41, C43, C110, C115]
gap_types: [Definitional, Tradeoff, Assumed prerequisite]
status: draft
---

# F25 — Working with Exceptions

**Source repo:** `realworld-activity-exceptions` · **Kind:** activity · **Prerequisites:** F18, F24

## Why this module exists
[ADDED] Programs meet bad input and missing files. This module covers throwing, catching, choosing an exception type, and defining your own.

## Read first (pre-lessons)
- [exceptions](../../concepts/exceptions.md) — checked vs unchecked; custom exceptions; catch vs propagate
- [files-and-csv](../../concepts/files-and-csv.md) — reading fortunes.txt (provided code)

## Revisit
- [loops](../../concepts/loops.md) — do-while (first appearance, unannounced)
- [input-validation](../../concepts/input-validation.md) — isValid: throw vs return
- [console-input](../../concepts/console-input.md) — re-prompt on bad input

## The activity
[ACTIVITY] "Java Program picks a random lucky number or a fortune, but only if exceptions are handled". In `Main.java`:
- "TODO: wrap the code inside the do-while loop with a try/catch block"
- "TODO: throw correct exception in method signature"
- `processInput`: "only turn the input from a String into an int … TODO: fill in the method; experiment with invalid input to decide which exception to use"
- `isValid`: "TODO: fill in this method; throw IllegalArgumentException if the number is invalid otherwise return true"
- `checkForEmptyString`: "throw a custom Exception … With message: 'Invalid input: Empty string entered.' … TODO: … throw CustomEmptyStringException if the input is empty string"
- "TODO: fill in the class to define CustomEmptyStringException which extends Exception"
Tests: `testIsValid_ValidInput/InvalidInput`, `testProcessInput_ValidInput/InvalidInput`, `testCustomException`. "DO NOT attempt to run these tests until you have resolved the compiler issues!"

## How to run it
From the repo root: `./gradlew test` runs the provided tests (JUnit 5). `./gradlew run` runs `Main`. In IntelliJ, open the folder as a Gradle project and run tests from the gutter. Read the test names first: they are the checklist. The test file won't compile until `CustomEmptyStringException` exists, which is why the warning is there.

## Module notes
[ADDED] "Experiment with invalid input to decide which exception to use" is the instruction to type `abc` and read the stack trace (`NumberFormatException`). Then notice that `CustomEmptyStringException extends Exception` is **checked**, so every method that throws it must declare `throws`. That's the compiler error the test file warns about.

## Flags in the source
- Comment says "CustomWhiteSpaceException"; the class and test use `CustomEmptyStringException` (inventory flag 19).

## After you finish
- [Main](02-debrief-main.md)
