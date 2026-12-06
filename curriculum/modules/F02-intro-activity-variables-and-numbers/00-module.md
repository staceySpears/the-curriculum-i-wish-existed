---
repo: intro-activity-variables-and-numbers
activity: Main
concepts: [C108]
gap_types: [Definitional, Debugging]
status: draft
---

# F02 — Variables and Numbers

**Source repo:** `intro-activity-variables-and-numbers` · **Kind:** activity · **Prerequisites:** F01

## Why this module exists
[ADDED] Every program stores and computes values. This module makes types and arithmetic explicit before they cause invisible bugs (integer division, precedence).

## Read first (pre-lessons)
- [variables-and-types](../../concepts/variables-and-types.md) — types, operators, precedence, int vs double division, camelCase names

## Revisit
- [running-java](../../concepts/running-java.md) — compile and run each change

## The activity
[ACTIVITY] Nine numbered exercises in `src/Main.java`, each between "Do not modify" separator lines:
1. "Print the number 16 to the console."
2. "Print the result of the expression six divided by three"
3. "Add parenthesis to the expression below so that it prints 16 to the console (instead of 13)"
4. "Un-comment the following variable, and then … print it"
5. "create an double variable called 'otherNumber', assign the number 4.25"
6. "multiply myFavoriteNumber by otherNumber and assign that to a new double variable called 'result'"
7. "Create two int Variables, called 'a' and 'b' … Subtract b from a … (This should print a negative number!)"
8–9. "For each of the following four things, create a variable with a meaningful name … Remember to use camelCase" (pets, sunglasses, meal rating, days since grocery store)

Expected output is listed at the bottom: `Exercise One 16 … Exercise Six 25.5 Exercise Seven -3 …`.

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'** (README: "To test, run the __main()__ method by going to the __Run__ menu"). There are no tests and no Gradle build: you check the console output against the expected output written in the comments. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] Exercise 3 is precedence: `*` binds tighter than `+`. Exercise 6 mixes `int` and `double`. The result is a double because one operand is. Try `7 / 2` yourself even though no exercise asks; it's the bug F04 warns about.

## Flags in the source
- "create an double variable" (typo for "a double").

## After you finish
- [Main](02-debrief-main.md)
