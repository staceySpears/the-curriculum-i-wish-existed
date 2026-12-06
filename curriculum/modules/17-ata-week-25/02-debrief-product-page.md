---
repo: ata-week-25
activity: Groupwork (ProductPage)
concepts: [C52, C53, C54, C55, C48, C27, C29, C76]
gap_types: [Conceptual bridge, Procedural]
status: draft
---

# Debrief — Groupwork (ProductPage)
**Source:** ata-week-25 / Groupwork (ProductPage) · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [17](00-module.md)

## What you built
Shorter versions of `ProductPage` helper methods (first buying option, main image URL, LOOK-variant image, product query),
each scored against a stated par.

## Why it was designed this way
[ADDED] Code golf makes you learn the stream and Optional APIs well enough to compress them. It also makes you notice when the
shortest version is the hardest to read.

## What to notice
- `getFirstBuyingOption` as given: `if (!list.isEmpty()) return list.stream().findFirst(); return Optional.empty();`.
  `findFirst()` already returns empty for an empty stream, so the `if` is redundant:
  `return productV2.buyingOptions().stream().findFirst();`.
- Par is a target, not a rule. In code review, prefer the version a teammate can read in one pass.
- The code is adapted from an Amazon codebase (internal URLs, `@author` tags), so it's realistic legacy code to read.

## Where people get stuck
- Golfing away null safety, e.g. calling `.get(0)` on a list that may be empty.

## Flags in the source
- Amazon-internal URLs; blank "Your score:" lines; scoring method not documented (flag 9).

## Connects forward
C76 (code golf vs readability) has no card. This debrief is the only treatment, and module 18's puzzles are the counterweight:
there, clarity of algorithm matters more than brevity.
