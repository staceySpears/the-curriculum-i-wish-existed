---
repo: ata-week-14
activity: StacksAndQueues/SentenceBuilder
concepts: [C77, C78, C79, C80, C81, C15, C16, C56, C69, C70, C57, C31, C97, C39]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — StacksAndQueues/SentenceBuilder
**Source:** ata-week-14 / StacksAndQueues/SentenceBuilder · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [09](00-module.md)

## What you built
An undo stack of words: `addWord` pushes, `undo` pops (or returns `null` if empty), `getSentenceWords` returns the stack's
`toString()`.

## Why it was designed this way
[ADDED] "Undo" is the canonical LIFO use case. The app adds "fiend", undoes it, adds "friend".

## What to notice
- `getSentenceWords` relies on `Stack.toString()` (inherited from `Vector`), which prints bottom-to-top as
  `[Hello, there, my, friend]`. The tests expect that format, including `[]` when empty.
- `undo_undoInTheMiddleOfSentence…` confirms you can only undo the *last* word.

## Where people get stuck
- Switching to `ArrayDeque` without checking: its `toString()` prints in pop order (top first), so the expected string
  would reverse.

## Flags in the source
- None beyond the general note that `Stack` is a legacy class.

## Connects forward
The same push/pop discipline powers the brace matcher below.
