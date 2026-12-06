---
repo: ata-code-puzzles-set-one
activity: GettingStarted/Coins
concepts: [C94, C93, C97, C98, C99, C100, C101, C102, C30, C31]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — GettingStarted/Coins
**Source:** ata-code-puzzles-set-one / GettingStarted/Coins · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [10](00-module.md)

## What you built
`anyPairSumsToBalance` (does any pair sum to the balance?) and `findPairsThatSumToBalance` (list all such pairs).

## Why it was designed this way
[ADDED] Pair-sum is the canonical "nested loops → hash set" optimisation ([hash lookup](01-pre-hash-lookup.md)).
Duplicates in the input make the second method interesting.

## What to notice
- Brute force: two loops, `j > i`, O(n²). Optimised: one pass, and for each `v` check whether `balance - v` is in a
  `Set` of values seen so far, then add `v`. O(n) time, O(n) space.
- Checking *before* adding stops a single value from pairing with itself (`balance = 10`, `v = 5`, only one 5).
- For "all pairs" with duplicates, a frequency `Map<Integer, Integer>` handles `[5, 5]` correctly. Decide whether `(3,7)`
  and `(7,3)` count as the same pair: `Pair` defines `equals`, so look there.

## Where people get stuck
- Renaming the methods. The source warns: "if you change the name of these methods you must also update the KenzieCoinsTest".

## Flags in the source
- Checked in as stubs (flag 43).

## Connects forward
Module 18's ThreeSum combines this idea with sorting and two pointers.
