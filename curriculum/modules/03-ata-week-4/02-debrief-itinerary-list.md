---
repo: ata-week-4
activity: Lists/ItineraryList
concepts: [C25, C26, C27, C28, C23, C24, C106, C11, C18]
gap_types: [Definitional, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — Lists/ItineraryList
**Source:** ata-week-4 / Lists/ItineraryList · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [03](00-module.md)

## What you built
An `Itinerary` class backed by a `List<Destination>`: add, remove by index, count, list of locations, and total days.

## Why it was designed this way
[ADDED] Wrapping a list behind domain methods (`addDestination`, `getTotalNumberOfDays`) is encapsulation. Callers can't break
the itinerary's rules by touching the list directly.

## What to notice
- `removeDestination_fromEmptyItinerary_throwsIndexOutOfBoundsException`: letting the list's own exception propagate is the spec.
- `getListOfLocations_…_orderOfLocationsMatchesOrderOfDestinations`: a derived list must keep order.
- Empty-itinerary tests for every method (0 days, empty list).

## Where people get stuck
- Returning the internal list itself from a getter (callers can mutate it).

## Flags in the source
- None found.

## Connects forward
Defensive copies are tested explicitly in module 05 Portfolio.
