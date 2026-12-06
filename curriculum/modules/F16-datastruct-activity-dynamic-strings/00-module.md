---
repo: datastruct-activity-dynamic-strings
activity: Main
concepts: [C24, C112]
gap_types: [Contextual, Tradeoff]
status: draft
---

# F16 — Dynamic Strings (StringBuilder)

**Source repo:** `datastruct-activity-dynamic-strings` · **Kind:** activity · **Prerequisites:** F12, F13

## Why this module exists
[ADDED] Building text efficiently. This is where `StringBuilder` is introduced; the strings card supplies the *why* the repo leaves out.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [strings](../../concepts/strings.md) — immutability, and why repeated + is slow; the StringBuilder section

## The activity
[ACTIVITY] "Using Dynamic Strings":
1. "Create a StringBuilder and initialize it with the given name. Return the StringBuilder object"
2. "create comma separated list of all the items … 'Cat, Dog, Mouse, Rabbit' … Add each word separately using the .append method (don't use +)"
3. "Replace the substring with the value of replacementValue … convert the content String into a StringBuilder. Then, using the .replace() method … Hint: You will first have to determine the start and end index of the substring"
4. "Convert the Array into a sentence … 'My favorite characters are Superman, Wonder Woman, Batman, and Godzilla.'"

Expected prints include "Wesley of Florin" and "My favorite characters are Westley, Buttercup, Vizzini, and Fezzik."

## How to run it
From the repo root: `./gradlew test` runs the provided `MainTest` (JUnit 5). `./gradlew run` runs `com.kenzie.app.Main` (`mainClassName` in `build.gradle`). In IntelliJ, open the folder as a Gradle project and use the green ▶ next to each test. Read the test names first: they are a precise list of what's checked.

## Module notes
[ADDED] Exercise 4 is the fencepost problem again (F09's displayArray) plus a special case for the last item. Decide the separator *before* appending each item based on its index. That pattern returns in F18.

## Flags in the source
- "Targeted Session: StringBuilder 11-04-21" is your attendance note (flag 23).

## After you finish
- [Main](02-debrief-main.md)
