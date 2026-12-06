---
repo: intro-activity-mad-libs
activity: Main
concepts: [C60, C112]
gap_types: [Assumed prerequisite]
status: draft
---

# F11 — Mad Libs

**Source repo:** `intro-activity-mad-libs` · **Kind:** activity · **Prerequisites:** F04

## Why this module exists
[ADDED] A playful console program combining input and string building. Its instructions didn't survive, so this module reconstructs a reasonable target and labels it as such.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [console-input](../../concepts/console-input.md) — prompt and read several words
- [strings](../../concepts/strings.md) — building the story string

## The activity
[ACTIVITY] All that exists in `src/Main.java`:
> `/* Mad Libs */`
> `System.out.println("Welcome to Mad Libs!");`
> `// Write your code here`

README: "Follow the instructions on lms.kenzie.academy to complete this assignment." There is **no solution** in your repo.

[ADDED] Reconstructed task (not the original): prompt for 4–6 words by type (a noun, a plural noun, a verb, an adjective, a place, a number), then print a short story with the words substituted.

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'**. There are no tests and no Gradle build: check the console output by eye. Without an IDE: `javac src/Main.java -d out && java -cp out Main`.

## Module notes
[ADDED] Because nothing is checked, set your own acceptance criteria before coding: every prompt names the word type, empty input re-prompts, and the story prints on one line with correct spacing. That self-specification is a small version of ATA 01's test-case design.

## Flags in the source
- No instructions and no solution survive (inventory flag 22). The task above is reconstructed.

## After you finish
- [Main](02-debrief-main.md)
