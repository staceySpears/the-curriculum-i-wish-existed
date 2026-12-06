---
repo: intro-assessment-decision-making
activity: LifetimeSupply, FutureAge, TemperatureConversion
concepts: [C60, C108, C109]
gap_types: [Definitional, Debugging]
status: draft
---

# Debrief — LifetimeSupply, FutureAge, TemperatureConversion
**Source:** intro-assessment-decision-making / LifetimeSupply, FutureAge, TemperatureConversion · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F04](00-module.md)

## What you built
Three interactive console programs: a lifetime-snack calculator, a future-age calculator, and a two-way temperature
converter.

## Why it was designed this way
[ADDED] Each program adds one difficulty. LifetimeSupply is input + arithmetic + string building. FutureAge requires
noticing that one subtraction isn't enough (you don't know the month, so the answer is "N or N+1"). TemperatureConversion
adds a branch on input and the int-division trap.

## What to notice
- Reading with `nextLine()` and parsing yourself avoids the leftover-newline bug ([console-input](../../concepts/console-input.md)).
- `equalsIgnoreCase("c")` handles both cases in one test.
- `(f - 32) * 5 / 9` with an `int f` truncates. Make one operand a `double`.

## Where people get stuck
- `nextInt()` followed by `nextLine()` returns an empty string.
- Integer results in the converter (`71` instead of `71.6`).
- Message formatting mismatches (missing space or degree symbol).

## Flags in the source
- "browser window" and "Step File" wording.

## Connects forward
F10, F18, F25, and F28 are all console-input programs. F25/F28 add `try/catch` for bad input. Later, services get input
from HTTP instead (F26, ATA 13).
