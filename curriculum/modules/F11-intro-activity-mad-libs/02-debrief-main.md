---
repo: intro-activity-mad-libs
activity: Main
concepts: [C60, C112]
gap_types: [Assumed prerequisite]
status: draft
---

# Debrief — Main
**Source:** intro-activity-mad-libs / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F11](00-module.md)

## What you built
[ADDED] If you did the reconstructed task: an interactive story generator that reads typed words and splices them
into a template.

## Why it was designed this way
[ADDED] This is a guess, since the original text is lost. Mad Libs is a low-stakes way to practise `Scanner` and string
concatenation with output you can check by eye.

## What to notice
- Storing each answer in a well-named variable (`pluralNoun`, not `s3`) makes the template readable.
- A template with many `+` pieces is a good place to try `String.format("The %s %s over the %s.", adj, noun, place)`.

## Where people get stuck
- Missing spaces between concatenated pieces.
- `nextInt()` for the number, then a skipped prompt ([console-input](../../concepts/console-input.md)).

## Flags in the source
- Activity not recoverable from the repo. Treat it as optional.

## Connects forward
F18's RSVP formatter is the same skill with rules, plus a test.
