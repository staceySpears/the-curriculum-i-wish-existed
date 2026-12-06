---
repo: datastruct-activity-modifying-arrays
activity: Main
concepts: [C23, C118, C01, C02]
gap_types: [Procedural, Tradeoff, Assumed prerequisite]
status: draft
---

# F13 — Modifying Arrays

**Source repo:** `datastruct-activity-modifying-arrays` · **Kind:** activity · **Prerequisites:** F08, F09

## Why this module exists
[ADDED] Arrays done properly: modify in place, filter into a right-sized result, reverse with a swap. It's also the first repo with Gradle, a library, and provided tests.

## Read first (pre-lessons)
- [gradle-and-libraries](../../concepts/gradle-and-libraries.md) — first build.gradle; Apache Commons ArrayUtils
- [junit](../../concepts/junit.md) — first provided test file: read it, run it

## Revisit
- [arrays](../../concepts/arrays.md) — in-place vs new array; count-then-copy
- [loops](../../concepts/loops.md) — Random bounds (1–27)

## The activity
[ACTIVITY] "Complete the Following Exercises (1-6) WITHOUT using ArrayUtils. Do not alter the print statements in the Main method":
1. "Increment every number in the array by one"
2. "Fill the array with random positive numbers up to 27 (Values from 1 to 27)"
3. "Add values to the new array if they are greater than or equal to 10. Do not modify the input array. Notice that you don't know how big this new array should be! … You will have to loop TWICE"
4. "Add every number in the array and return the sum"
5. "Replace all instances of the given wordToReplace in the words array with the new value"
6. "Reverse the order of every element in the array. This should be done in-place … WITHOUT using ArrayUtils.reverse() … you will need to create a 'temp' variable"

"Complete the Following Exercises (7 and 8) USING ArrayUtils": 7. reverse; 8. "Remove the last instance of the given number … Hint: You should be able to do this using two different ArrayUtils methods together".

## How to run it
From the repo root: `./gradlew test` runs the provided `MainTest` (JUnit 5). `./gradlew run` runs `com.kenzie.app.Main` (`mainClassName` in `build.gradle`). In IntelliJ, open the folder as a Gradle project and use the green ▶ next to each test. Read the test names first: they are a precise list of what's checked.

## Module notes
[ADDED] Exercise 5 is a trap if you use for-each: assigning to the loop variable changes nothing (your commented-out attempt shows exactly this). Exercise 8: `ArrayUtils.lastIndexOf` + `ArrayUtils.remove(array, index)`. The point of 1–6 without the library is to know what 7–8 hide.

## Flags in the source
- Test comments number the exercises differently from `Main.java` (tests: Ex1 random, Ex2 increment, Ex8 "return 3 random elements … shuffled"). `Main.java` is authoritative (inventory flag 13).
- Learner notes and a "Q & A 10/16/2021" attribution in comments are history (flag 23).

## After you finish
- [Main](02-debrief-main.md)
