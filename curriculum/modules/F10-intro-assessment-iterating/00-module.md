---
repo: intro-assessment-iterating
activity: Main
concepts: [C111, C110, C112, C60]
gap_types: [Contextual, Debugging]
status: draft
---

# F10 — Iterating (assessment)

**Source repo:** `intro-assessment-iterating` · **Kind:** assessment · **Prerequisites:** F09, F12

## Why this module exists
[ADDED] A small but complete program: read text from the user, analyze it in several ways, report results, each in its own method.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [methods](../../concepts/methods.md) — one job per method
- [strings](../../concepts/strings.md) — split, punctuation, empty words
- [console-input](../../concepts/console-input.md) — reading a whole line

## The activity
[ACTIVITY] Only method stubs and names survive in `src/Main.java` (README: "All work will be completed in the src/Main.java class"):
"create formatString(String str) method", "countVowel", "countPunctuation", "countLetters(Char c, String str)", "countWords(String word, String str)", "longestWord", "shortestWord", "lastThreeWords", "displayPrompt()", "displayResults() method to print the output to the screen".
Inline guidance in your solution: "No trailing or leading punctuation, remove that first" and "remove whitespace characters or empty strings".

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'** (README: "To test, run the __main()__ method by going to the __Run__ menu"). There are no tests and no Gradle build: you check the console output against the expected output written in the comments. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] The full task text was on the LMS. What survives is the method list, which is itself a design: prompt, format, eight analyses, display. Note the separation: `displayResults` prints, and everything else returns values. Your note "I was only able to complete this by watching the Loom video" is honest history. Redo it without the video as a self-check.

## Flags in the source
- Instructions not in repo beyond method names (reconstructed from the stubs).
- Learner note in comments (inventory flag 23).

## After you finish
- [Main](02-debrief-main.md)
