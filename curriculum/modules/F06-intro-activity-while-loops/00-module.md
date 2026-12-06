---
repo: intro-activity-while-loops
activity: Main
concepts: [C110]
gap_types: [Debugging]
status: draft
---

# F06 — While Loops

**Source repo:** `intro-activity-while-loops` · **Kind:** activity · **Prerequisites:** F03

## Why this module exists
[ADDED] Repetition. `while` is the most general loop, and the four parts every loop needs (start, test, body, progress) are clearest here.

## Read first (pre-lessons)
- [loops](../../concepts/loops.md) — the four parts of a loop, infinite loops, off-by-one

## Revisit
- —

## The activity
[ACTIVITY] Ten katas in `src/Main.java`, sharing one `index` variable: "Use this as your index variable in all of your loops. But remember to reset it to zero … before each of your loop statements!" Output format: "Print each of your arrays on one line, with a space between each number … print a blank line after each kata".
1. Modify a loop to log 0–9. 2. "Fix the following infinite loop … What is it missing? … prints 15 and then stops." 3. Count 1–20. 4. Evens 2–20. 5. Odds 1–19. 6. Multiples of 5 to 100. 7. 20 down to 1. 8. Evens 20→2. 9. Odds 19→1. 10. Multiples of 5, 100→5.

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'** (README: "To test, run the __main()__ method by going to the __Run__ menu"). There are no tests and no Gradle build: you check the console output against the expected output written in the comments. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] Kata 2 is the most valuable. Name which of the four loop parts was missing. For katas 4–10, there are two approaches: step by 2 (`index += 2`), or step by 1 and filter with `%`. Stepping does half the work. Filtering is more general. Both are acceptable.

## Flags in the source
- Odd-numbers kata: "(This should include the number 9, and the number 1…)" should say 19 (inventory flag 15).

## After you finish
- [Main](02-debrief-main.md)
