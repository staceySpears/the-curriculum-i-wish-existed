---
repo: intro-assessment-iterating
activity: Main
concepts: [C111, C110, C112, C60]
gap_types: [Contextual, Debugging]
status: draft
---

# Debrief — Main
**Source:** intro-assessment-iterating / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F10](00-module.md)

## What you built
A text analyzer: prompt for a sentence, normalize it, then count vowels, punctuation, a letter, a word; find the
longest, shortest, and last three words; display everything.

## Why it was designed this way
[ADDED] It forces decomposition. Ten small methods are easier to get right one at a time than one 150-line `main`.
`formatString` exists so every analysis works on the same cleaned text.

## What to notice
- Clean once (`formatString`), then analyze.
- Empty strings from `split` (double spaces, trailing punctuation) break word counts. Filter them out.
- Longest/shortest are the max/min accumulator patterns from F07, applied to `word.length()`.

## Where people get stuck
- Counting punctuation as part of words ("dog." ≠ "dog").
- `lastThreeWords` on input with fewer than three words (index out of bounds).
- Methods that print instead of return.

## Flags in the source
- Task text reconstructed from method names.

## Connects forward
ATA 02 WordAnalyzer debugs similar character-scanning code. ATA 17 streams can express several of these analyses in a
line each.
