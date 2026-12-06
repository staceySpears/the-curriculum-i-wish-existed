---
repo: hello-world
activity: Main
concepts: [C107, C14]
gap_types: [Definitional, Procedural]
status: draft
---

# F01 — Hello World

**Source repo:** `hello-world` · **Kind:** assessment · **Prerequisites:** none

## Why this module exists
[ADDED] This is the toolchain check. Before you learn anything about Java, you prove you can edit a file, run it, see output, and turn it in with Git. Every later module assumes all four.

## Read first (pre-lessons)
- [running-java](../../concepts/running-java.md) — what compile/start/run mean, and how to read the first error
- [git-and-workflow](../../concepts/git-and-workflow.md) — commit and push is how work was turned in

## Revisit
- —

## The activity
[ACTIVITY] `Main.java` (the repo has no `src/` folder):
> `System.out.println("Hello World!");`
> `// Edit the following line and put in your name`

README: "Follow the instruction on lms.kenzie.academy to complete this assignment." (The LMS text is not in the repo.)

## How to run it
Open the folder in IntelliJ, open `Main.java`, click the green ▶ next to `main`. Or `javac Main.java && java Main`.

## Module notes
[ADDED] Nothing to design yet. Even so, deliberately break it once: delete a semicolon, misspell `main`, throw an exception. Read the three kinds of error from the running-java card. Recognizing them now saves hours later.

## Flags in the source
- README says "Follow the instruction" (singular); harmless.

## After you finish
- [Main](02-debrief-main.md)
