---
repo: ata-week-2
activity: Debugging/WordAnalyzer
concepts: [C02, C04, C05, C06, C07, C22, C46, C55, C60, C62, C63, C65, C18]
gap_types: [Procedural, Debugging, Contextual, Conceptual bridge]
status: draft
---

# Debrief — Debugging/WordAnalyzer
**Source:** ata-week-2 / Debugging/WordAnalyzer · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [02](00-module.md)

## What you built
Fixes for the planted bugs in `firstRepeatedCharacter`, `firstMultipleCharacter`, and `countRepeatedCharacters`, found by
stepping through `WordAnalyzerTest` in the debugger.

## Why it was designed this way
[ADDED] The bugs are small off-by-one and indexing errors that are hard to spot by reading and obvious when you watch the
variables. That's the lesson: [use the debugger](01-pre-debugger.md), don't guess.

## What to notice
- `firstRepeatedCharacter` loops to `length() - 1` because it reads `i + 1`. That bound is correct; confirm it in the debugger.
- `find(c, start)` searches from `start + 1`, so a character never matches itself.
- `countRepeatedCharacters` needs `repeatsPreviousCharacter(i)` to detect the *start* of a group, which reads `i - 1`. Starting
  the loop at 1 avoids an out-of-bounds read but skips a group at index 0. The correct fix starts at 0 and guards
  `i == 0 || !repeatsPreviousCharacter(i)`.

## Where people get stuck
- Changing the expected values in the test instead of the code.
- Stepping over `find(...)` when the bug is inside it.

## Flags in the source
- **The third bug is still present** in the checked-in code (loop starts at `i = 1`). Hand-traced, `"aabbcdaaaadcbb"` returns
  3, but the test expects 4. Not changed here: per the source rules, flagged rather than fixed.
- "Brazil package" in the test Javadoc is an Amazon-internal build reference.

## Connects forward
You'll debug DAO wiring in module 07, cache staleness in module 12, and integration failures in module 14 the same way.
