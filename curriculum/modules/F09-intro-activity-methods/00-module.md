---
repo: intro-activity-methods
activity: Main
concepts: [C111]
gap_types: [Definitional, Contextual]
status: draft
---

# F09 — Methods

**Source repo:** `intro-activity-methods` · **Kind:** activity · **Prerequisites:** F07

## Why this module exists
[ADDED] The first time you write reusable, named units of logic. Every class, test, and API later is built from methods.

## Read first (pre-lessons)
- [methods](../../concepts/methods.md) — parameters, return values, static, why separate computing from printing

## Revisit
- [strings](../../concepts/strings.md) — split, toCharArray, case-insensitive counting

## The activity
[ACTIVITY] "Create the following helper methods … Your methods should all be public static methods":
- `displayArray` — "Use curly braces when you write out. Do not use Arrays.toString() … Make sure to not have an extra comma at the end of the last element." Example `>> { This,is,an,array }`.
- `convertString()` — "takes a string and returns an array of individual words".
- `countLetter()` — "takes two arguments, a character and a string … Count both upper and lower case versions".

Then "Calling Methods" katas: display the words of three test strings; count "the" (any case) using `convertString`; count "a"; call `countLetter` for each vowel and print the total.

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'** (README: "To test, run the __main()__ method by going to the __Run__ menu"). There are no tests and no Gradle build: you check the console output against the expected output written in the comments. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] The payoff is the vowel kata: five calls to one method instead of five copies of a loop. If you find yourself copying a loop into a kata, it should be a method call.

## Flags in the source
- None found.

## After you finish
- [Main](02-debrief-main.md)
