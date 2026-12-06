---
repo: intro-activity-manipulating-strings
activity: Main
concepts: [C112]
gap_types: [Definitional, Debugging]
status: draft
---

# Debrief — Main
**Source:** intro-activity-manipulating-strings / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F12](00-module.md)

## What you built
Eleven string katas: slicing, searching, splitting, filtering words, and counting characters.

## Why it was designed this way
[ADDED] Each kata uses one method on the same sentence, so you learn the method and not the data. The worked outputs
(`" b"`, `"boolean is even"`) let you calibrate the indexing rules.

## What to notice
- `substring(start, end)` is end-exclusive. `substring(s.length() - 12)` takes the last 12 characters.
- `lastIndexOf(" ") + 1` finds the start of the last word.
- Case-insensitive counting: `Character.toLowerCase(c) == 't'`.

## Where people get stuck
- Off-by-one on the "position" katas.
- Splitting on `" "` when there are double spaces, giving empty words.
- Comparing `char` to `"t"` (a String), which doesn't compile.

## Flags in the source
None. The repo includes a committed `out/` folder (build output).

## Connects forward
F09 and F10 wrap these calls in methods. F16 builds strings efficiently with `StringBuilder`. ATA 10 window puzzles index
into strings constantly.
