---
repo: datastruct-activity-dynamic-arrays
activity: Main
concepts: [C28, C32]
gap_types: [Definitional, Tradeoff]
status: draft
---

# F17 — Dynamic Arrays (ArrayList)

**Source repo:** `datastruct-activity-dynamic-arrays` · **Kind:** activity · **Prerequisites:** F13

## Why this module exists
[ADDED] The growable list that fixes every fixed-size pain from F07, F08, and F13. It's also where generics appear without introduction.

## Read first (pre-lessons)
- [lists](../../concepts/lists.md) — ArrayList operations; List interface; ArrayList vs LinkedList
- [generics](../../concepts/generics.md) — what <String> means; why List<int> is illegal

## Revisit
- [arrays](../../concepts/arrays.md) — converting to and from arrays

## The activity
[ACTIVITY] "Using Dynamic Arrays … If a method returns null, "", or 0, replace that return value":
1. "Create a new ArrayList instance. Add each of the foods to the list. Then return it"
2. "Find the size of favoriteFood using the pre-defined method in Java"
3. "Access the element at a particular index using the pre-defined method"
4. "Iterate through favoriteFood and count the number of times you find the String 'Cake'"
5. "Replace the element at index with the replacementValue"
6. "Sort favoriteFood alphabetically … Hint: Don't use the ArrayList sort method, there is an easier one inside Collections"
7. "Convert the ArrayList to a String[] array" · 8. "Convert inputStrings to an ArrayList"

## How to run it
From the repo root: `./gradlew test` runs the provided `MainTest` (JUnit 5). `./gradlew run` runs `com.kenzie.app.Main` (`mainClassName` in `build.gradle`). In IntelliJ, open the folder as a Gradle project and use the green ▶ next to each test. Read the test names first: they are a precise list of what's checked.

## Module notes
[ADDED] Compare each exercise with its F05/F13 array equivalent. `add` has no array equivalent at all, and that's the point. Exercise 6's hint points to `Collections.sort(list)`. `list.sort(null)` does the same. Neither is "easier"; it's a matter of style.

## Flags in the source
- Test comment for Ex4 says "Print each element in input"; `Main.java` asks to count "Cake" (inventory flag 14).

## After you finish
- [Main](02-debrief-main.md)
