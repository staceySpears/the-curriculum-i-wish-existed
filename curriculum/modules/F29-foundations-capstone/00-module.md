---
repo: foundations-capstone
activity: Main, CustomHttpClient, Clues/CluesDTO/Category/Game
concepts: [C114, C56, C69, C60, C110, C119]
gap_types: [Procedural, Tradeoff]
status: draft
---

# F29 — Foundations Capstone: Trivia Game

**Source repo:** `foundations-capstone` · **Kind:** project · **Prerequisites:** F27, F28

## Why this module exists
[ADDED] An open-ended program using everything in Part I: HTTP, JSON, DTOs, input, loops, randomness, and scoring. Only the minimum requirements are fixed.

## Read first (pre-lessons)
- No new cards in this module. Everything it needs is under *Revisit*.

## Revisit
- [http-and-json](../../concepts/http-and-json.md) — write sendGET
- [dtos-and-models](../../concepts/dtos-and-models.md) — Clues/CluesDTO/Category/Game model the JSON
- [console-input](../../concepts/console-input.md) — reading answers
- [loops](../../concepts/loops.md) — 10 rounds; Random selection
- [methods](../../concepts/methods.md) — decompose main

## The activity
[ACTIVITY] `Main.java` requirements block:
> "Java Fundamentals Capstone project:
> - Define as many variables, properties, and methods as you decide are necessary to solve the program requirements.
> - You are not limited to only the class files included here
> - You must write the HTTP GET call inside the CustomHttpClient.sendGET(String URL) method definition provided
> - Your program execution must run from the main() method in Main.java
> - The rest is up to you. Good luck and happy coding!"

`GET_URL = "https://jservice.kenzie.academy/api/clues"`. `CustomHttpClient`: "TODO: Write sendGET method that takes URL and returns response". Test: `canSendGET`. Your planning comments describe the intended game: 10 random category/question pairs, read an answer, "conditional to check if userAnswer equals clues.getAnswer", score, "Tally 'final' total".

## How to run it
From the repo root: `./gradlew test` runs the provided tests (JUnit 5). `./gradlew run` runs `Main`. In IntelliJ, open the folder as a Gradle project and run tests from the gutter. Read the test names first: they are the checklist. **If the external API is down:** the repo has saved responses (`clues.json`). Point a temporary method at the file (`Files.readString`) so you can practise the JSON-mapping half on its own.

## Module notes
[ADDED] Write your own spec before coding, since the requirements leave it open: rounds, how answers are compared (case, whitespace, HTML tags in answers), what's shown on wrong answers, and the final score format. Then break `main` into methods (`fetchClues`, `pickRandom`, `askQuestion`, `isCorrect`, `printScore`). Your notes ("In this scope, if I print … I only get one pair?") show the cost of a 90-line `main`.

## Flags in the source
- Only a requirements block and your planning notes survive. The game rules above are reconstructed from those notes.
- jservice.kenzie.academy availability not guaranteed (flag 24). The trivia API it mirrors is a well-known public dataset; only the data format is used.

## After you finish
- [Main, CustomHttpClient, Clues/CluesDTO/Category/Game](02-debrief-trivia-capstone.md)
