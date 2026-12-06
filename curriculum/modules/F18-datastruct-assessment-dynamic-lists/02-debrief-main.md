---
repo: datastruct-assessment-dynamic-lists
activity: Main
concepts: [C28, C24, C60, C110]
gap_types: [Debugging]
status: draft
---

# Debrief — Main
**Source:** datastruct-assessment-dynamic-lists / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F18](00-module.md)

## What you built
An RSVP console app that reads names until a blank line, then prints them as a natural-language list.

## Why it was designed this way
[ADDED] It combines the three previous modules (input, lists, StringBuilder), and the three output formats test whether
your separator logic handles its boundary cases (1, 2, many).

## What to notice
- Sentinel loop: `while (!(name = in.nextLine()).isEmpty()) list.add(name);`
- Formatting branches on `list.size()`: 1 → name; 2 → "A and B"; 3+ → commas with ", and " before the last.
- The Oxford comma appears only in the 3+ case.

## Where people get stuck
- "A, and B" for two names.
- Using `next()` instead of `nextLine()`, which breaks names with spaces.

## Flags in the source
- Session note.

## Connects forward
The same "format a list for humans" problem returns in ATA 17 (`Collectors.joining`), where it becomes one line.
