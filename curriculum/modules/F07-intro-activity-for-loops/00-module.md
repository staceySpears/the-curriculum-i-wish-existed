---
repo: intro-activity-for-loops
activity: Main
concepts: [C110, C23]
gap_types: [Tradeoff, Debugging]
status: draft
---

# F07 — For Loops

**Source repo:** `intro-activity-for-loops` · **Kind:** activity · **Prerequisites:** F05, F06

## Why this module exists
[ADDED] Counting loops and loops over arrays: the accumulator patterns (sum, product, max, filter) that most later algorithms are built from.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [loops](../../concepts/loops.md) — for vs while vs for-each; accumulators
- [arrays](../../concepts/arrays.md) — filtering into a new array

## The activity
[ACTIVITY] In `src/Main.java`:
1. Change a two-pass loop to log 0–9. 2. Count 1–20. 3. Evens 2–20.
4. "First fix this int array to have the proper syntax for declaring an array".
5. Print every number in `numbers`. 6. Print numbers "LESS THAN (but not including) 20".
7. "multiply every number … Hint: This should output 451440000 … Hint 2: Remember that 0 times anything is 0. So your result variable should not start at zero".
8. "find the largest number … The largest number is 36 … (But don't hardcode that, find it with a loop…)".
9. "filter out every number smaller than 10 … This should produce a new array … It is okay to hardcode the size of the new array".

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'** (README: "To test, run the __main()__ method by going to the __Run__ menu"). There are no tests and no Gradle build: you check the console output against the expected output written in the comments. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] Exercise 9 allows a hard-coded result size. F13 Exercise Three removes that crutch (count first, then copy). Notice which exercises *need* the index (none of 5–9) and could be for-each loops.

## Flags in the source
- None found.

## After you finish
- [Main](02-debrief-main.md)
