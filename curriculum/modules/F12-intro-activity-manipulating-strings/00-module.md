---
repo: intro-activity-manipulating-strings
activity: Main
concepts: [C112]
gap_types: [Definitional, Debugging]
status: draft
---

# F12 — Manipulating Strings

**Source repo:** `intro-activity-manipulating-strings` · **Kind:** activity · **Prerequisites:** F07

## Why this module exists
[ADDED] Text is most of the data you'll handle. This module tours the String methods you'll use constantly and their 0-based, end-exclusive indexing.

## Read first (pre-lessons)
- [strings](../../concepts/strings.md) — substring/indexOf/split/toCharArray; immutability

## Revisit
- [loops](../../concepts/loops.md) — for-each over a char array
- [arrays](../../concepts/arrays.md) — split returns an array

## The activity
[ACTIVITY] Katas on one sentence, `bestThing`. "Each one should be displayed in this manner: System.out.println("Kata 0"); …":
- "uses 'substring' to return a string with the first 14 characters" · "the last 12 characters"
- "the characters between the 3rd and 5th position … (i.e., ' b')" · "between the 23rd and 38th position … (i.e., 'boolean is even')"
- "returns an array that contains each word" · "finds … the index of 'only'" · "the index of the last word"
- "an array with all the words … that start with a 'b'"
- "converts the String … into an array of characters" · count "a" with for-each · count "t" "in uppercase or lowercase"

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'**. There are no tests and no Gradle build: check the console output by eye. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] The two "position" katas give the expected output. Use them to work out whether the authors meant 0- or 1-based positions, and whether the end is inclusive, before you write `substring`. "Last 12 characters" should use `length() - 12`, not a hard-coded index.

## Flags in the source
- None found.

## After you finish
- [Main](02-debrief-main.md)
