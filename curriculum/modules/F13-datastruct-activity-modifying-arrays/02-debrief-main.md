---
repo: datastruct-activity-modifying-arrays
activity: Main
concepts: [C23, C118, C01, C02]
gap_types: [Procedural, Tradeoff, Assumed prerequisite]
status: draft
---

# Debrief — Main
**Source:** datastruct-activity-modifying-arrays / Main · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [F13](00-module.md)

## What you built
Eight array operations: increment, random fill, filter into a new array, sum, replace, in-place reverse, then a library
reverse and "remove last occurrence".

## Why it was designed this way
[ADDED] It contrasts *in place* (1, 2, 5, 6 change the input) with *new array* (3 leaves the input alone), and *by hand*
with *by library*. The two-loop filter is the honest cost of fixed-size arrays. It's why `ArrayList` exists (F17).

## What to notice
- In-place reverse swaps `i` with `length - 1 - i` and stops at the middle. Going all the way un-reverses it.
- Random 1–27: `random.nextInt(27) + 1`. Your note about a stray zero is this off-by-one.
- `ArrayUtils.remove` returns a **new** array. Arrays can't shrink.

## Where people get stuck
- Reverse loop running to `length` instead of `length / 2`.
- for-each replacement not sticking.
- Gradle not synced in the IDE, so `org.apache.commons` isn't found.

## Flags in the source
- Test vs Main exercise numbering mismatch.

## Connects forward
ATA 03 ATAStringBuilder grows a `char[]` by hand (copy to a bigger array). ATA 18 TwoPointer uses the same `i` / `n-1-i`
convergence as in-place reverse.
