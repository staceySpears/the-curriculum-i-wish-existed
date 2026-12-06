---
repo: ata-code-puzzles-set-two
activity: TwoPointer/ThreeSum
concepts: [C105, C103, C104, C106, C93, C94, C27, C30]
gap_types: [Procedural, Conceptual bridge]
status: draft
---

# Debrief — TwoPointer/ThreeSum
**Source:** ata-code-puzzles-set-two / TwoPointer/ThreeSum · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [18](00-module.md)

## What you built
Sort; for each `i` (while `nums[i] <= 0`), run a two-pointer search on the rest for pairs summing to `-nums[i]`; skip
duplicates.

## Why it was designed this way
[ADDED] Brute force is O(n³). Sorting (O(n log n)) makes two-pointer search possible, so each `i` costs O(n) and the whole
thing is O(n²). An alternative is a hash set per `i` ([hash lookup](../10-ata-code-puzzles-set-one/01-pre-hash-lookup.md)).

## What to notice
- `nums[i] <= 0` stops early: if the smallest of three sorted numbers is positive, the sum can't be 0.
- The duplicate-skipping lines are needed for general inputs. With unique elements (per the Javadoc) they're harmless.

## Where people get stuck
- Forgetting to move *both* pointers after a match, which loops forever.

## Flags in the source
- `Arrays.sort` mutates the caller's array. `// CodeCite: LeetCode`.

## Connects forward
Coins (module 10) was 2-sum; this is the same idea one level up.
