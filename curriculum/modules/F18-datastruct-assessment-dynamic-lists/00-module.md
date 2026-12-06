---
repo: datastruct-assessment-dynamic-lists
activity: Main
concepts: [C28, C24, C60, C110]
gap_types: [Debugging]
status: draft
---

# F18 — Dynamic Lists (assessment)

**Source repo:** `datastruct-assessment-dynamic-lists` · **Kind:** assessment · **Prerequisites:** F16, F17

## Why this module exists
[ADDED] A complete small app: input loop with a sentinel, a growing list, and formatted output with three cases.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [console-input](../../concepts/console-input.md) — blank line as the stop signal
- [lists](../../concepts/lists.md) — collect into a list
- [strings](../../concepts/strings.md) — StringBuilder sentence formatting

## The activity
[ACTIVITY] RSVP application in `Main.java`:
- "Step 1 - Print out a welcome message and instructions"
- "Step 2 - In a loop, collect each attendee name and store it in a list"
- "Step 3 - when they enter a blank name, then stop looping"
- "Step 4 - Then iterate over the attendee list to create the output string (using StringBuilder!)"
- "three distinct formats": "You have invited: Leslie Knope, April Ludgate, and Ron Swanson" / "Leslie Knope and Ron Swanson" / "Leslie Knope". "Your output should exactly match".
Tests: `containsYouHaveInvited`, `addMultipleAttendees`, `addTwoAttendees`, `addOneAttendee`.

## How to run it
From the repo root: `./gradlew test` runs the provided `MainTest` (JUnit 5). `./gradlew run` runs `com.kenzie.app.Main` (`mainClassName` in `build.gradle`). In IntelliJ, open the folder as a Gradle project and use the green ▶ next to each test. Read the test names first: they are a precise list of what's checked. The tests feed `System.in` and capture `System.out`, so exact text matters.

## Module notes
[ADDED] Zero attendees isn't specified. Decide what should happen and make it explicit (even just "You have invited: "). Spotting the unspecified case is the edge-case habit ATA 01 turns into a test plan.

## Flags in the source
- "Targeted Session: RSVP Application 11-02-21" is your note (flag 23).

## After you finish
- [Main](02-debrief-main.md)
