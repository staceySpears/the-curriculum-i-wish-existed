---
repo: intro-assessment-programming-logic
activity: Main
concepts: [C110, C23, C109]
gap_types: [Debugging]
status: draft
---

# F08 — Programming Logic (assessment)

**Source repo:** `intro-assessment-programming-logic` · **Kind:** assessment · **Prerequisites:** F07

## Why this module exists
[ADDED] Checks that you can combine loops, arrays, and conditionals without step-by-step hints.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [loops](../../concepts/loops.md) — accumulators
- [arrays](../../concepts/arrays.md) — building result arrays
- [lists](../../concepts/lists.md) — optional: an ArrayList avoids pre-sizing result arrays

## The activity
[ACTIVITY] "Do not directly modify this array! … Using this array and loops, determine the following:"
- "The largest number in the array" · "The smallest number" · "The sum of all the numbers"
- "The average value … (the sum of all values divided by the number of values) — Hint: This should be a double"
- "A list of all even numbers" · "A list of all odd numbers" · "A list of all numbers divisible by 8"

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'** (README: "To test, run the __main()__ method by going to the __Run__ menu"). There are no tests and no Gradle build: you check the console output against the expected output written in the comments. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] The three "list of …" items are where your own notes in the repo show the struggle ("keep getting error that I can't convert an int to an int[]", "This works but prints a list and not an array"). Two clean options: count-then-copy into an `int[]` (see the arrays card), or collect into an `ArrayList<Integer>` and print it. The second is taught in F17.

## Flags in the source
- Your learner notes are left in comments (inventory flag 23). They're history, not instructions.

## After you finish
- [Main](02-debrief-main.md)
