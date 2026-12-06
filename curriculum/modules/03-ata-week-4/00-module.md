---
repo: ata-week-4
activity: Comparable/UserPageVisit, GroupActivity/BigSpender, Lists/ItineraryList, StringBuilder/ATAStringBuilder
concepts: [C25, C26, C27, C28, C23, C24, C106, C11, C18]
gap_types: [Definitional, Tradeoff, Conceptual bridge]
status: draft
---

# 03 — Comparable, Comparator, Lists, and StringBuilder

**Source repo:** `ata-week-4` · **Kind:** activities (3) + group activity · **Prerequisites:** 02

## Why this module exists
[ADDED] Collections stop being black boxes: you define how your objects compare and sort, and you build a growable sequence yourself.

## Read first (pre-lessons)
- [comparable-and-comparator](../../concepts/comparable-and-comparator.md) — natural order, `compareTo` contract, `Comparator` for other orders
- [equals-and-hashcode](../../concepts/equals-and-hashcode.md) — BigSpender tests `equals`; `compareTo` must agree with it
- [maps-and-sets](../../concepts/maps-and-sets.md) — used heavily from module 05 on and never introduced; read it now

**Module-local lessons:**
- [How growable sequences work](01-pre-dynamic-array-internals.md) — ATAStringBuilder is a hand-built mutable sequence

## Revisit
- [lists](../../concepts/lists.md) — ItineraryList wraps a `List<Destination>`
- [generics](../../concepts/generics.md) — `Comparable<T>`, `List<T>`
- [uml-class-diagrams](../../concepts/uml-class-diagrams.md) — BigSpender ships `bigspender_CD.puml`
- [enums](../../concepts/enums.md) — `ServiceType`

## The activity
[ACTIVITY]
- **Comparable/UserPageVisit**: "PARTICIPANTS: implement compareTo method here" (by `userId`, then page), then "PARTICIPANTS: add logic to implement groupUserPageVisits here". The aggregator groups visits "in correct order before applying aggregation".
- **GroupActivity/BigSpender**: AWS customer spend types (`Customer`, `CustomerServiceSpend`, `CustomerTotalSpend`). "PARTICIPANTS: add implementations to these tests of compareTo", "PARTICIPANTS: Which list needs to be sorted and returned?", "PARTICIPANTS: Implement according to Javadoc and README". Class diagram `bigspender_CD.puml`.
- **Lists/ItineraryList**: `Itinerary` "supports is to add, get or remove a destination", plus derived lists and totals ("// Implement the method here" ×6).
- **StringBuilder/ATAStringBuilder**: "A mutable sequence of characters" backed by `List<Character>`; Completion + two Extension test classes.

## How to run it
From the repo root (it is a multi-project Gradle build): `./gradlew comparable-userpagevisit-test` per the repo README. Also `groupactivity-bigspender-test`, `lists-itinerarylist-test`, `stringbuilder-atastringbuilder-test`. In IntelliJ, open the repo root as a Gradle project; run tests from the gutter. Read the test names first: they are the checklist.

## Module notes
[ADDED] UserPageVisit and BigSpender are the same skill twice (first solo, then as a team). ItineraryList and ATAStringBuilder are both "wrap a List and expose a narrower API", which is encapsulation with bounds checking. Watch the index rules: `insert` allows `index == length()`; `charAt` and `remove` don't.

## Flags in the source
- README describes the StringBuilder task as "Run the SubscribeAndSave CLI" (copy-paste; flag 2).
- BigSpender test typo `compareTo_withEarlierCustomerName_returnsPostiive` (flag 27).

## After you finish
- [Comparable/UserPageVisit](02-debrief-user-page-visit.md)
- [GroupActivity/BigSpender](02-debrief-big-spender.md)
- [Lists/ItineraryList](02-debrief-itinerary-list.md)
- [StringBuilder/ATAStringBuilder](02-debrief-ata-string-builder.md)
