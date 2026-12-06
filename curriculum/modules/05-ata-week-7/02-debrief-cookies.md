---
repo: ata-week-7
activity: HandlingExceptions/Cookies
concepts: [C05, C08, C20, C21, C25, C29, C34, C39, C40, C41, C42, C43, C72, C18]
gap_types: [Definitional, Procedural, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — HandlingExceptions/Cookies
**Source:** ata-week-7 / HandlingExceptions/Cookies · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [05](00-module.md)

## What you built
`CookiePackager.addCookie` (inspect, crumble wrong sizes, box the rest, start a new box when full) and `ProductionLine.run`,
which wraps allergen failures into `CookieProductionException`.

## Why it was designed this way
[ADDED] One pipeline needs all three exception strategies: **handle** (size → crumble), **propagate** (allergen out of the
packager), and **wrap** (production line → domain exception with cause).

## What to notice
- The packager loops over a list of `CookieInspector`s, so polymorphism decides which checks run.
- `addCookie_cookieContainsPeanuts_propagatesException` means: don't catch the allergen exception in the packager.
- `CookieBox` throws `ArrayIndexOutOfBoundsException` at 10 cookies. Check `isFull` first rather than catching that.
- `hashCode_sameObjects_sameHashcode` is the first explicit test of the equals/hashCode rule
  ([equals-and-hashcode](../../concepts/equals-and-hashcode.md)).

## Where people get stuck
- Using exceptions for normal control flow (catching the full-box exception).
- Losing the cause when wrapping: pass `e` to the new exception's constructor.

## Flags in the source
- None found. The hints are pseudocode only; hint 2 adds the size-check step that hint 1 leaves out.

## Connects forward
RackMonitor (this module) and every DAO/service boundary later translate exceptions the same way.
