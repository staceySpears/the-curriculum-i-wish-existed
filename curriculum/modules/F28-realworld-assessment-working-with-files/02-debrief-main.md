---
repo: realworld-assessment-working-with-files
activity: Main
concepts: [C115, C116, C40, C60]
gap_types: [Procedural, Debugging]
status: draft
---

# Debrief — Main
**Source:** realworld-assessment-working-with-files / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F28](00-module.md)

## What you built
A CSV reader that loads weather data into a 2-D array, plus a validated prompt for week (1–10) and day (1–7) using
`NumberFormatException` and two custom exceptions.

## Why it was designed this way
[ADDED] It separates file I/O, parsing into a structure, and validated user input. Each part is tested separately
(`testReadCSVFromFile`, `testCreateMultidimensionalArray`, the input tests).

## What to notice
- Rows = lines minus header; columns = `split(",").length` of a row.
- `table[r][c]` indexing; `week` and `day` map to row arithmetic.
- Custom exceptions carry the message variables the spec provides.

## Where people get stuck
- Relative path differences between IDE and Gradle runs ([files-and-csv](../../concepts/files-and-csv.md)).
- Re-prompt loop not resetting after a caught exception.

## Flags in the source
- Range errors terminate rather than re-prompt (by spec).

## Connects forward
ATA 09 moves data from files into DynamoDB. ATA 17 FileValidator processes file data with streams.
