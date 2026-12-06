---
repo: intro-activity-arrays
activity: Main
concepts: [C23]
gap_types: [Definitional]
status: draft
---

# F05 — Arrays

**Source repo:** `intro-activity-arrays` · **Kind:** activity · **Prerequisites:** F02

## Why this module exists
[ADDED] The first data structure: many values under one name, accessed by position. Loops (F06–F07) are mostly about arrays.

## Read first (pre-lessons)
- [arrays](../../concepts/arrays.md) — fixed size, 0-based indexing, length, why arrays can't grow

## Revisit
- —

## The activity
[ACTIVITY] Four exercises in `src/Main.java`:
1. "Accessing an array — First, Log the word 'jumped' to the console by accessing it in the array. Second, Log the last word of the array".
2. "Adding up Numbers — … just access every index of the array and add up the numbers in one big equation."
3. "Creating an array — … initialize with the names of five different colors … named 'colors' … displayArray(colors); Then Log the length of the array (it should print 5)".
4. "Updating an array — Add 5 names … Using the index variable, assign the name 'Albert' to the given index."

A provided `displayArray` helper is marked "Do not change this code".

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'** (README: "To test, run the __main()__ method by going to the __Run__ menu"). There are no tests and no Gradle build: you check the console output against the expected output written in the comments. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] Exercise 2 deliberately forbids loops so you feel the pain loops remove. For "the last word", use `arr[arr.length - 1]`, not a hard-coded index. That version still works when the array changes.

## Flags in the source
- None found.

## After you finish
- [Main](02-debrief-main.md)
