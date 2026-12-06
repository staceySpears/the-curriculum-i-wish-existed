---
repo: datastruct-activity-dynamic-strings
activity: Main
concepts: [C24, C112]
gap_types: [Contextual, Tradeoff]
status: draft
---

# Debrief — Main
**Source:** datastruct-activity-dynamic-strings / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F16](00-module.md)

## What you built
Four `StringBuilder` exercises: construct, append a list, replace by index range, and build a grammatical sentence.

## Why it was designed this way
[ADDED] "Don't use +" forces you to work with the mutable buffer. The repo never says *why*: each `+` on a String copies
everything built so far ([strings](../../concepts/strings.md)).

## What to notice
- `sb.replace(start, end, value)` needs indices: `int start = content.indexOf(sub); int end = start + sub.length();`.
- Separator logic: `", "` between items, `", and "` before the last item, `"."` at the end.
- `StringBuilder` methods return the builder, so calls chain: `sb.append(a).append(", ").append(b)`.

## Where people get stuck
- Trailing comma or missing "and".
- Using `String.replace` (fine, but not what the exercise asks you to practise).

## Flags in the source
- Session note in comments.

## Connects forward
F18 reuses the sentence pattern. ATA 03 ATAStringBuilder has you implement a StringBuilder yourself.
