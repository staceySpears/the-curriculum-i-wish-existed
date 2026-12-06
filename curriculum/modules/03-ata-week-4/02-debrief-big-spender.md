---
repo: ata-week-4
activity: GroupActivity/BigSpender
concepts: [C25, C26, C27, C28, C23, C24, C106, C11, C18]
gap_types: [Definitional, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — GroupActivity/BigSpender
**Source:** ata-week-4 / GroupActivity/BigSpender · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [03](00-module.md)

## What you built
`compareTo`/`equals` on the spend types and `AwsCustomerStatistics` methods that return spend reports in the required order.

## Why it was designed this way
[ADDED] The team must decide which ordering is *natural* (name, then join date) and which is report-specific (largest spender
first). The second is a `Comparator`, not `compareTo`.

## What to notice
- `CustomerTest` asks you to write the `compareTo` tests yourself ("PARTICIPANTS: add implementations to these tests…") and to
  leave the `equals` tests alone.
- "nedflix is the largest total spender so they should be first" is a descending, non-natural order.
- The `.puml` diagram shows which types wrap which. Read it before coding.

## Where people get stuck
- Sorting the wrong list ("Which list needs to be sorted and returned?").
- Reversing natural order by negating `compareTo` results instead of `Comparator.reversed()`.

## Flags in the source
- Test name typo `…returnsPostiive`.

## Connects forward
Comparators feed the greedy and two-pointer puzzles in module 18 ([greedy](../../concepts/greedy.md)).
