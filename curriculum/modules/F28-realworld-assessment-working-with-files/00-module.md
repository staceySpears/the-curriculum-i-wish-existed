---
repo: realworld-assessment-working-with-files
activity: Main
concepts: [C115, C116, C40, C60]
gap_types: [Procedural, Debugging]
status: draft
---

# F28 — Working with Files (assessment)

**Source repo:** `realworld-assessment-working-with-files` · **Kind:** assessment · **Prerequisites:** F25

## Why this module exists
[ADDED] Read a real CSV into a 2-D array and let a user query it, with validation through custom exceptions.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [files-and-csv](../../concepts/files-and-csv.md) — readString, header removal, split
- [arrays](../../concepts/arrays.md) — 2-D arrays
- [exceptions](../../concepts/exceptions.md) — custom exceptions and re-prompting

## The activity
[ACTIVITY] `Main.java`: "create custom exceptions InvalidWeekException and InvalidDayOfWeekException first", "removes the CSV header … DO NOT MODIFY THIS METHOD", "read in the file and return its contents", "create a multidimensional array with numRows rows and numColumns columns / use a nested loop to loop through each line of the CSV".
Input: "wrap the code inside the do-part of the do-while loop with a try/catch block. When the exception is caught, print the message from variable integerExceptionWeekMessage", "Throw an InvalidWeekException if the week entered is greater than 10 or less than 1 … Use a try/catch block here to catch the exception and print the message before adding an empty return statement." Same for day of week (1–7).
Data: `austin_weather.csv`, `austin_weather_test.csv`. Tests: `testReadCSVFromFile`, `testCreateMultidimensionalArray`, `testRunMainBadWeekInput_Word/Number`, `…_Word_ThenGoodInput`, `testRunMainBadDayInput_Word/Number`.

## How to run it
From the repo root: `./gradlew test` runs the provided tests (JUnit 5). `./gradlew run` runs `Main`. In IntelliJ, open the folder as a Gradle project and run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] Two failure kinds, two mechanisms: "not a number" → `NumberFormatException` (re-prompt in the loop); "number out of range" → your custom exception (print and `return`). Ask whether both should re-prompt. The spec says no, and a real UI probably would.

## Flags in the source
- "print the message … before adding an empty return statement" means a bad range ends the program instead of re-prompting. That's a spec choice worth questioning.

## After you finish
- [Main](02-debrief-main.md)
