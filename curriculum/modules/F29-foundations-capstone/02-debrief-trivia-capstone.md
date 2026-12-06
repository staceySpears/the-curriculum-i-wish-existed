---
repo: foundations-capstone
activity: Main, CustomHttpClient, Clues/CluesDTO/Category/Game
concepts: [C114, C56, C69, C60, C110, C119]
gap_types: [Procedural, Tradeoff]
status: draft
---

# Debrief — Main, CustomHttpClient, Clues/CluesDTO/Category/Game
**Source:** foundations-capstone / Main, CustomHttpClient, Clues/CluesDTO/Category/Game · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F29](00-module.md)

## What you built
A console trivia game: fetch clues over HTTP, deserialize into DTOs, pick 10 at random, quiz the user, and score.

## Why it was designed this way
[ADDED] A capstone with minimal requirements tests *design*, not syntax. Nobody tells you how to split the work, so the
structure you choose is what's being assessed.

## What to notice
- Fetch once, then work from the in-memory list. Don't call the API every round.
- Answer comparison is the hard part: normalize (trim, lowercase, strip HTML like `<i>`) before `equals`.
- Avoid repeated questions: shuffle the list (`Collections.shuffle`) and take the first 10.

## Where people get stuck
- Logic living in `main` with scattered `static` fields (your commented `count/score/total`).
- `nextInt()`/`nextLine()` mixing when asking for answers.
- The API being unavailable. Use `clues.json`.

## Flags in the source
- Reconstructed rules. External API.

## Connects forward
ATA 01 starts the professional track: test plans first, then code. Take one lesson from this capstone into it: write
the acceptance criteria before the code.
