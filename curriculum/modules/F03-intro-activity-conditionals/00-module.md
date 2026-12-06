---
repo: intro-activity-conditionals
activity: Main
concepts: [C109]
gap_types: [Contextual, Debugging]
status: draft
---

# F03 — Conditionals

**Source repo:** `intro-activity-conditionals` · **Kind:** activity · **Prerequisites:** F02

## Why this module exists
[ADDED] Programs make decisions. This module teaches the `if/else` chain and, more importantly, that the order of conditions decides the outcome.

## Read first (pre-lessons)
- [conditionals](../../concepts/conditionals.md) — if/else-if/else as a sieve; most specific first; && || !; String equality

## Revisit
- [variables-and-types](../../concepts/variables-and-types.md) — % remainder for even/odd

## The activity
[ACTIVITY] Four exercises in `src/Main.java`:
1. "Is it larger than 10?" — "Create an if statement that checks if number is greater than 10."
2. "Determining a color" — if / else if / else for "blue", "red", "green", else "It is a different color".
3. Even/odd — "Hint: The Numbers Reading explains how to do this … look for the 'Remainder' operator."
4. Number ranges — "Between 10 and 20!", "20 or greater!", "16!", "10 or less!". "A good practice is to take the most restrictive condition and check it first (like 16), then work your way to the most broad condition."

"When you are done … remove any extraneous System.out.println() statements".

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'** (README: "To test, run the __main()__ method by going to the __Run__ menu"). There are no tests and no Gradle build: you check the console output against the expected output written in the comments. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] Exercise 4 is the real lesson. 16 is also 'between 10 and 20', so it must be tested first. Change the variable to 3, 13, 16, 20 and confirm each branch. Testing boundary values is the habit ATA 01 formalizes as edge cases.

## Flags in the source
- Exercise 4 reuses the heading "Determining a color" but is about number ranges (inventory flag 16).

## After you finish
- [Main](02-debrief-main.md)
