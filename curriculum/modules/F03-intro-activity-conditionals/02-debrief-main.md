---
repo: intro-activity-conditionals
activity: Main
concepts: [C109]
gap_types: [Contextual, Debugging]
status: draft
---

# Debrief — Main
**Source:** intro-activity-conditionals / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F03](00-module.md)

## What you built
Four decision blocks: a single `if`, a color chain, even/odd, and overlapping numeric ranges.

## Why it was designed this way
[ADDED] It builds up from one branch → a chain → a computed condition (`%`) → overlapping conditions where order matters.
The last exercise names the principle ("most restrictive first") because it's the one people get wrong.

## What to notice
- An `else if` chain stops at the first match.
- `value % 2 == 0` is the even test.
- Ranges are written as `n > 10 && n < 20`, not `10 < n < 20` (which doesn't compile in Java).

## Where people get stuck
- `if (color == "blue")` *happens* to work with literals (string interning) and then fails with user input. Use
  `.equals`.
- "16" never prints because the 10–20 branch comes first.

## Flags in the source
- Copy-pasted heading on Exercise 4.

## Connects forward
F04 applies conditionals to user input. Later, long type-based `if` chains become polymorphism (F20, ATA 04).
